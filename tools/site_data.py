"""Bundle local data as a script so the site also runs from file://."""
import json
import re
from pathlib import Path
from speech import ipa
from workshop import collections


def bundle(tables=None):
    def read(name):
        return Path(name).read_text(encoding="utf8")

    def rows(name):
        if tables and name in tables:
            return tables[name]
        return json.loads(read(f"data/{name}.json"))

    words = [dict(x, ipa=ipa(x["form"])) for x in rows("lexicon") if x["status"]!="retired"]
    corpus = rows("corpus")
    answers = dict(re.findall(r"^(\d+)\. (.*)$",read("docs/answers.md").split("###")[0],re.M))
    lessons = []
    for section in re.split(r"^## \d+ · ",read("docs/course.md"),flags=re.M)[1:]:
        title,body = section.split("\n",1)
        exercises = [[prompt,answers[i]] for i,prompt in re.findall(r"^(\d+)\. (.*)$",body,re.M)]
        lessons.append(dict(title=title,goal=body.strip().split("\n")[0],exercises=exercises,
                            speak=body.split("**Speak**")[1].split("\n")[0].strip(" —")))
    grammar = read("docs/grammar.md")
    rules = rows("rules")
    for rule in rules:
        rid = rule["id"]
        line = grammar.split(f'id="{rid}"></a>')[1].splitlines()[0]
        rule["text"] = line.replace("**","")[len(rid):].strip(" |").split(" | ")[0]
    tutor = rows("tutor")
    ids = {x["id"] for x in corpus}
    known = {w["form"].lower() for w in words}
    for turn in tutor:
        if turn["response"] not in ids or any(set(re.findall("[a-zé-]+",t))-known for t in turn["inputs"]):
            raise ValueError(f"Unknown tutor reference {turn}")
    slots = rows("slots")
    practice = rows("practice")
    for item in practice:
        vocabulary = set((item["pattern"]+" "+item["reply"]).lower().rstrip("?").split())-{"*"}
        if (vocabulary | set(slots[item["slots"]])) - known:
            raise ValueError(f"Unknown tutor word {item}")
        if not set(item["rules"]) <= {r["id"] for r in rules}:
            raise ValueError("Unknown tutor rule")
    trials = rows("trials")
    stories = {item["id"] for item in rows("anthology")}
    if [t["id"] for t in trials] != ["A","B"]:
        raise ValueError("Both trial rounds are required")
    corpus_by_id = {r["id"]:r for r in corpus}
    for trial in trials:
        if trial["story"] not in stories or len(trial["checks"]) != 8 or len(trial["meeting"])!=2 or not set(trial["meeting"]) <= ids:
            raise ValueError(f'Incomplete trial {trial["id"]}')
        for rid in trial["meeting"]:
            time = re.search(r"\d{2}:\d{2}", corpus_by_id[rid]["english"])
            if not time or time[0] not in trial["task"] or time[0] not in trial["checks"][1]:
                raise ValueError(f"{rid} trial prompt and time disagree")
    first = rows("first-steps")
    playable = {w["id"] for w in words} | {t.split()[1] for d in rows("dialogues") for t in d["turns"]}
    for card in first:
        if card["id"] not in playable or card["correct"] not in range(len(card["options"])):
            raise ValueError(f'Invalid beginner card {card["id"]}')
    content = dict(domains=rows("domains"),notes=rows("sense-notes"),workshop=collections(),publicLife=rows("public-life"),first=first,trials=trials,anthology=rows("anthology"),slots=slots,practice=practice,tutor=tutor,words=words,corpus=corpus,rules=rules,lessons=lessons,dialogues=rows("dialogues"),listening=rows("listening"))
    return "const DATA="+json.dumps(content,ensure_ascii=False,separators=(",",":"))+";\n"


if __name__=="__main__":
    Path("web/data.js").write_text(bundle(),encoding="utf8")
