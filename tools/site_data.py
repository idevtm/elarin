"""Bundle local data as a script so the site also runs from file://."""
import json
import re
from pathlib import Path
from speech import ipa


def bundle():
    def read(name):
        return Path(name).read_text(encoding="utf8")

    def rows(name):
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
    content = dict(anthology=rows("anthology"),slots=slots,practice=practice,tutor=tutor,words=words,corpus=corpus,rules=rules,lessons=lessons,dialogues=rows("dialogues"),listening=rows("listening"))
    return "const DATA="+json.dumps(content,ensure_ascii=False,separators=(",",":"))+";\n"


if __name__=="__main__":
    Path("web/data.js").write_text(bundle(),encoding="utf8")
