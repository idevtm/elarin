"""Audit the development data against the immutable private distribution."""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys


def load(name):
    return json.loads(Path("data",name+".json").read_text(encoding="utf-8"))


def audit(stage):
    targets={18:(8000,22000),19:(10000,30000)}
    tables={}
    for name in ("lexicon","corpus","rules"):
        rows=tables[name]=load(name)
        original=json.loads(subprocess.check_output(["git","show",f"v1.0.0:data/{name}.json"]))
        if original != [r for r in rows if r["status"]=="accepted"]:
            raise ValueError(f"{name} differs from the approved version, check decisions before changing the baseline")
    counts=Counter(r["family"] for r in tables["lexicon"] if r["status"]!="retired")
    if stage==20:
        additions={w["id"] for w in tables["lexicon"] if int(w["id"][1:])>40001}
        documented=[e["word"] for d in load("domains") for e in d["entries"]]
        if len(set(documented))!=len(documented) or set(documented)!=additions:
            raise ValueError("Specialist additions require a unique translation need")
        if counts["core"]!=10000 or not 30000<counts["compound"]<=50000:
            raise ValueError(f"Outside the specialist expansion range {counts}")
    elif (counts["core"],counts["compound"])!=targets[stage]:
        raise ValueError(f"Unexpected M{stage} counts {counts}")
    for name in tables:
        unresolved={r["id"] for r in tables[name] if r["status"]=="unresolved"}
        expected={"lexicon":{"L022"},"corpus":{"U11","U16","U17"},"rules":set()}[name]
        if unresolved!=expected:
            raise ValueError(f"Review changes to the unresolved register for {name}")
    print(f"M{stage} counts and all three v1.0.0 snapshots verified")


if __name__=="__main__":
    audit(int(sys.argv[1]))
