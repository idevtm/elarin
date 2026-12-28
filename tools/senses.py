"""Cross-reference authored usage notes and rank review needs."""
from collections import Counter
import json
from pathlib import Path


def notes():
    return json.loads(Path("data/sense-notes.json").read_text(encoding="utf-8"))


def audit_pages(entries, corpus):
    lex={w["id"]:w for w in entries if w["status"]!="retired"}
    directly=Counter(i for r in corpus if r["status"]!="retired" for i in r.get("words",[]))
    parts=Counter(i for w in lex.values() for i in w.get("parts") or [])
    text=["# Choosing a word", "", "These editorial notes compare uses. A shared English translation does not guarantee that two words can be swapped in a compound.",""]
    assigned=set()
    for note in sorted(notes(), key=lambda n:n["head"]):
        ids=note["ids"]
        if len(set(ids))!=len(ids) or set(ids)&assigned or not set(ids)<=lex.keys():
            raise ValueError(f'Check comparison {note["head"]}')
        assigned.update(ids)
        text.extend(["## "+note["head"].capitalize(),"",note["note"],""])
        for rid in ids:
            w=lex[rid]
            text.append(f'- [{w["form"]}](elarin.md#{rid}) · {", ".join(w["senses"])} · {directly[rid]} direct uses · {parts[rid]} formations')
        text.append("")
    unused=[]
    for rid,w in sorted(lex.items(),key=lambda x:int(x[0][1:])):
        if w["family"]=="core" and not directly[rid] and not parts[rid]:
            unused.append(f'|[{rid}](elarin.md#{rid})|{w["form"]}|{w["senses"][0]}|{w["status"]}|')
    gaps=["# Core entries awaiting context","",
          f"{len(unused):,} active base entries have neither a direct glossed use nor a link as a component. Prioritize them in new translations. The list excludes attested components even if they have no standalone example.","",
          "|Entry|Form|First sense|Status|","|---|---|---|---|",*unused]
    return {"generated/meanings.md":"\n".join(text),"generated/gaps.md":"\n".join(gaps)+"\n"}
