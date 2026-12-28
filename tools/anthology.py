"""One set of linked lines for the blind reader and annotated editions."""
from pathlib import Path
import json


def collection(corpus):
    items = json.loads(Path("data/anthology.json").read_text(encoding="utf8"))
    seen = set()
    for item in items:
        if not item["lines"] or item["id"] in seen or item["id"] in corpus:
            raise ValueError(f'Invalid anthology ID {item["id"]}')
        seen.add(item["id"])
        for rid in item["lines"]:
            if rid not in corpus or not corpus[rid].get("words") or corpus[rid]["origin"]!="new":
                raise ValueError(f"{rid} needs an original analyzed line")
        if "music" in item:
            if not Path("web/music",item["music"]+".mp3").is_file():
                raise ValueError(f'{item["id"]} missing instrumental')
    return items


def editions(corpus):
    blind = ["# Elarin · Reader", "", "Write a literal reading first. Then try a second version for a listening audience. Mark any guessed expressions.", ""]
    edition = ["# Three cups · Elarin anthology", "",
               "Original writing for the working edition. Try [the reader](reader.md) first. The three idioms and customs are new proposals. Each ID links to the glossed line.", ""]
    for item in collection(corpus):
        head = f'## {item["id"]} · {item["title"]}'
        blind.extend([head,""])
        edition.extend([head,"",f'**{item["english"]}** · {item["genre"]}',"",item["note"],""])
        if "music" in item:
            edition.extend([f'[Instrumental accompaniment](../web/music/{item["music"]}.mp3)',""])
        edition.extend(["|Line|Elarin|English|","|---|---|---|"])
        for rid in item["lines"]:
            r=corpus[rid]
            tag = item.get("speakers",{}).get(rid)
            prefix = f"**{tag}** · " if tag else ""
            blind.append("> "+prefix+r["text"]+"<br>")
            edition.append(f'|[{rid}](examples.md#{rid.lower()}--new)|{prefix}{r["text"]}|{r["english"]}|')
        blind.append("")
        edition.append("")
    return {"generated/reader.md":"\n".join(blind), "generated/anthology.md":"\n".join(edition)}
