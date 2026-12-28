"""Reproducible, accepted-only private v1.0 learner distribution."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED

from reference import pages
from site_data import bundle
from script import artifacts

NAME = "Elarin-1.0.0"


def read(path):
    return Path(path).read_text(encoding="utf-8")


def pack_json(value):
    return json.dumps(value, ensure_ascii=False, indent=2)+"\n"


def approved():
    if Path("data/public-life.json").exists():
        raise ValueError("Rebuild v1.0 from the M16 authoring commit. See docs/releasing.md.")
    tables = {}
    for key in ["lexicon","corpus","rules"]:
        tables[key] = [row for row in json.loads(read(f"data/{key}.json")) if row["status"]=="accepted"]
    words, examples, grammar = tables.values()
    ids = {w["id"] for w in words}
    example_ids = {row["id"] for row in examples}
    rules = {row["id"] for row in grammar}
    if Counter(w["family"] for w in words) != {"core":5000, "compound":10000} or len(rules)!=36:
        raise ValueError("Build from the reviewed M16 source revision")
    for w in words:
        if not set(w.get("parts") or [])<=ids or w.get("synonym",w["id"]) not in ids:
            raise ValueError(f'Unresolved family {w["id"]}')
    for row in examples:
        if not row.get("words") or not set(row["words"])<=ids or not set(row.get("rules",[]))<=rules:
            raise ValueError(f'Unresolved example {row["id"]}')
    for rule in grammar:
        if not set(rule["examples"])<=ids|example_ids:
            raise ValueError(f'Unresolved evidence {rule["id"]}')
    return tables


def files():
    tables=approved()
    words,examples,rules=tables.values()
    payload={}
    def add(name, value):
        if name in payload:
            raise ValueError(f"duplicate {name}")
        payload[name]=value.encode("utf-8") if isinstance(value,str) else value

    for key,rows in tables.items():
        add("data/"+key+".json",pack_json(rows))
    for key in ("first-steps","trials","dialogues","anthology","listening","tutor","slots","practice"):
        add("data/"+key+".json",read("data/"+key+".json"))
    for name,value in pages(words,examples).items():
        add(name,value.replace("review edition","v1.0").replace("Status applies to the analysis. Only the owner can approve entries.","The owner approved these entries for the private edition."))
    for name in ("grammar","course","answers","transfer","start","human-trials","listening","tutor","migration"):
        add("docs/"+name+".md",read("docs/"+name+".md"))
    add("README.md",read("docs/release-guide.md"))
    add("Open Elarin.html", '<!doctype html><meta charset="utf-8"><title>Elarin 1.0</title><meta http-equiv="refresh" content="0;url=web/index.html#start"><a href="web/index.html#start">Open First words</a>\n')
    for name in ("keyboard.js","keyboard.css","keyboard.html","practice.pdf","glyphs.json",
                 "fonts/ElarinOrbit.woff2","fonts/ElarinOrbit.otf","fonts/ElarinOrbit.ttf"):
        path="script/"+name
        add(path,Path(path).read_bytes())
    add("script/README.md",read("script/README.md").split("Rebuild fonts")[0].strip()+"\n")
    add("docs/blind.md",read("docs/blind.md").split("[Compare reader results]")[0].rstrip()+"\n")
    for path,text in artifacts(examples).items():
        add(path,text)
    for path in ["tools/native.py","tools/script.py","web/app.js","web/tutor.js","web/trial.js","web/style.css"]:
        add(path,read(path))
    add("web/index.html",read("web/index.html").replace("WORKING EDITION","VERSION 1.0"))
    add("web/data.js",bundle(tables))
    for name in ["tide","lamp"]:
        path=f"web/music/{name}.mp3"
        add(path,Path(path).read_bytes())
    audio_ids={w["id"] for w in words}|{"tea","separated"}
    for scene in json.loads(payload["data/dialogues.json"]):
        audio_ids.update(turn.split()[1] for turn in scene["turns"])
    manifest=json.loads(read("web/audio.json"))
    for rid in sorted(audio_ids):
        path=f"web/audio/{rid}.mp3"
        data=Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest()!=manifest[rid][1]:
            raise ValueError(f"Unexpected recording {rid}")
        add(path,data)
    add("web/audio.json",pack_json({rid:manifest[rid] for rid in sorted(audio_ids)}))
    add("SHA256SUMS","".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name,data in sorted(payload.items())))
    return payload


def build(dest):
    payload = files()
    dest.mkdir(parents=True,exist_ok=True)
    artifact = dest/(NAME+".zip")
    with ZipFile(artifact,"w") as archive:
        for name,body in sorted(payload.items()):
            entry=ZipInfo(NAME+"/"+name,(2026,12,28,0,0,0))
            entry.create_system=3
            entry.external_attr=0o100644<<16
            archive.writestr(entry,body,compress_type=ZIP_STORED if name.endswith(".mp3") else ZIP_DEFLATED)
    digest=hashlib.sha256(artifact.read_bytes()).hexdigest()
    (dest/(NAME+".zip.sha256")).write_text(f"{digest}  {artifact.name}\n")
    print(f"{artifact} · {len(payload)} files · {digest}")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("destination",type=Path)
    build(parser.parse_args().destination)
