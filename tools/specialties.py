"""Generate a register tying specialist vocabulary to actual translation problems."""
from collections import defaultdict
import json
from pathlib import Path


def register(lex, records):
    domains=json.loads(Path("data/domains.json").read_text(encoding="utf-8"))
    by_word=defaultdict(list)
    for rid,row in records.items():
        for word in set(row.get("words",[])):
            by_word[word].append(rid)
    out=["# Specialist translation notes","",
         "These working proposals come from AI translation trials. They still need human domain review and an owner decision. An existing expression takes precedence when it already covers the intended distinction.","",
         "Use the [blind field cases](specialist.md) first. Each example link opens its full gloss and English reading.",""]
    visited=set()
    for domain in domains:
        out.extend(["## "+domain["title"],"",domain["probe"],"",domain["finding"],"",
                    "|Proposed term|English|Why distinguish it?|Evidence|","|---|---|---|---|"])
        for entry in domain["entries"]:
            wid,rid=entry["word"],entry["example"]
            if wid in visited or lex[wid]["family"]!="compound" or rid not in by_word[wid]:
                raise ValueError(f"{wid} unlinked or repeated specialist entry")
            if not entry["need"].strip() or entry["need"].casefold()==lex[wid]["senses"][0].casefold():
                raise ValueError(f"{wid} missing translation rationale")
            visited.add(wid)
            term=lex[wid]
            need=entry["need"].replace("|","/")
            out.append(f'|[{term["form"]}](elarin.md#{wid})|{term["senses"][0]}|{need}|[{rid}](examples.md#{rid.lower()}--new)|')
        out.append("")
    return {"generated/specialties.md":"\n".join(out)}
