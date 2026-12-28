"""Generate review copies of the working indexes and aligned examples."""
import json
from pathlib import Path
from speech import ipa


def pages(entries, corpus):
    ordered = sorted(entries, key=lambda x: (x["form"].casefold(), x["id"]))
    spelling = "Look up words regardless of case. Source capitals are preserved. In sentences, capitalize the first word and names."
    forward = ["# Elarin → English · review edition", "",
               "Status applies to the analysis. Only the owner can approve entries.", "", spelling, "",
               "|Form|Reading|Senses|ID|Status|", "|---|---|---|---|---|"]
    reverse = ["# English → Elarin · review edition", "", spelling, "", "|Sense|Form|Entry|", "|---|---|---|"]
    senses = []
    for row in ordered:
        if row["status"] == "retired":
            continue
        rid, form = row["id"], row["form"]
        anchor = f'<a id="{rid}"></a>'
        forward.append(f'|{anchor}{form}|{ipa(form)}|{" · ".join(row["senses"])}|{rid}|{row["status"]}|')
        senses.extend((sense, form, rid) for sense in row["senses"])
    for sense, form, rid in sorted(senses, key=lambda x: (x[0].casefold(), x[1].casefold(), x[2])):
        reverse.append(f"|{sense}|{form}|[{rid}](elarin.md#{rid})|")
    examples = ["# Analyzed examples · review edition", "",
                "GEN marks possession, LOC a location and ALL a destination or recipient. PST marks past and FUT future.",
                "COP links a subject to a description or identity. NEG negates a predicate. Q marks a yes/no question.",
                "SG and PL distinguish singular and plural. Numbers indicate person.", ""]
    for row in corpus:
        if "words" not in row:
            continue
        links = [f"[{t}](elarin.md#{w})" for t, w in zip(row["text"].split(), row["words"])]
        rules = [f"[{g}](../docs/grammar.md#{g})" for g in row["rules"]]
        examples.extend([f'### {row["id"]} · {row["origin"]}', "", " ".join(links)+"  ",
                         " · ".join(row["gloss"])+"  ", row["english"], "", " ".join(rules), ""])
    return {f"generated/{name}.md": "\n".join(lines).rstrip()+"\n"
            for name, lines in zip(("elarin", "english", "examples"), (forward, reverse, examples))}


if __name__ == "__main__":
    for path, text in pages(*(json.loads(Path(f"data/{k}.json").read_text(encoding="utf8"))
                              for k in ("lexicon", "corpus"))).items():
        Path(path).write_text(text, encoding="utf8")
