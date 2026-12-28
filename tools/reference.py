"""Generate review copies of the working indexes and aligned examples."""
import json
from pathlib import Path
from speech import ipa
from anthology import editions
from coverage_report import review
from public_life import public_pages
from workshop import workshop_pages
from senses import audit_pages


def pages(entries, corpus):
    corpus = list(corpus)
    records = {row["id"]: row for row in corpus}
    dialogue = ["# Everyday conversations", "", "Read both roles, then cover the English and change one detail.", ""]
    for scene in json.loads(Path("data/dialogues.json").read_text(encoding="utf8")):
        dialogue.extend(["## " + scene["title"], "", "|Speaker|Elarin|English|Analysis|", "|---|---|---|---|"])
        for turn in scene["turns"]:
            speaker, rid = turn.split()
            row = records[rid]
            dialogue.append(f'|{speaker}|{row["text"]}|{row["english"]}|[{rid}](examples.md#{rid.lower()}--new)|')
        dialogue.extend(["", scene["try"], ""])
    ordered = sorted(entries, key=lambda x: (x["form"].casefold(), x["id"]))
    spelling = "Look up words regardless of case. Source capitals are preserved. In sentences, capitalize the first word and names."
    forward = ["# Elarin → English · review edition", "",
               "Status applies to the analysis. Only the owner can approve entries.", "", spelling, "",
               "|Form|Reading|Senses|ID|Status|", "|---|---|---|---|---|"]
    reverse = ["# English → Elarin · review edition", "", spelling, "", "|Sense|Form|Entry|", "|---|---|---|"]
    groups = {}
    senses = []
    for row in ordered:
        if row["status"] == "retired":
            continue
        rid, form = row["id"], row["form"]
        topic = row.get("topic", "Founding and core vocabulary")
        groups.setdefault(topic, []).append(f'|[{form}](elarin.md#{rid})|{ipa(form)}|{" · ".join(row["senses"])}|')
        anchor = f'<a id="{rid}"></a>'
        forward.append(f'|{anchor}{form}|{ipa(form)}|{" · ".join(row["senses"])}|{rid}|{row["status"]}|')
        senses.extend((sense, form, rid) for sense in row["senses"])
    senses.extend([("my (after the noun)", "na mi", "L044"), ("your (one listener, after the noun)", "na ti", "L044")])
    for sense, form, rid in sorted(senses, key=lambda x: (x[0].casefold(), x[1].casefold(), x[2])):
        reverse.append(f"|{sense}|{form}|[{rid}](elarin.md#{rid})|")
    examples = ["# Analyzed examples · review edition", "",
                "GEN marks possession, LOC a location and ALL a destination or recipient. PST marks past and FUT future.",
                "COP links a subject to a description or identity. NEG negates a predicate. Q marks a yes/no question.",
                "SG and PL distinguish singular and plural. Numbers indicate person. PL marks plural, PROG ongoing action and COMP completion.", ""]
    for row in corpus:
        if "words" not in row:
            continue
        links = [f"[{t}](elarin.md#{w})" for t, w in zip(row["text"].split(), row["words"])]
        rules = [f"[{g}](../docs/grammar.md#{g})" for g in row["rules"]]
        examples.extend([f'### {row["id"]} · {row["origin"]}', "", " ".join(links)+"<br>",
                         " · ".join(row["gloss"])+"<br>", row["english"], "", " ".join(rules), ""])
    topics = ["# Vocabulary by topic", "", "Follow any form to its status and stable ID. Core words are grouped separately.", ""]
    for topic, rows in sorted(groups.items()):
        topics.extend([f"## {topic}", "", "|Word|Pronunciation|English|", "|---|---|---|", *rows, ""])
    return {"generated/coverage.md":review(ordered,corpus)} | audit_pages(ordered,corpus) | editions(records) | public_pages(records) | workshop_pages(records,{w["id"]:w for w in ordered}) | {f"generated/{name}.md": "\n".join(lines).rstrip()+"\n"
            for name, lines in zip(("elarin", "english", "examples", "topics", "dialogue"), (forward, reverse, examples, topics, dialogue))}


if __name__ == "__main__":
    for path, text in pages(*(json.loads(Path(f"data/{k}.json").read_text(encoding="utf8"))
                              for k in ("lexicon", "corpus"))).items():
        Path(path).write_text(text, encoding="utf8")
