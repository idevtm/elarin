"""Cross-check every component pointer and the bilingual workshop glossary."""
import json
from pathlib import Path
from collections import defaultdict


def data(name):
    return json.loads(Path("data",name+".json").read_text(encoding="utf-8"))


def audit():
    lex={w["id"]:w for w in data("lexicon") if w["status"]!="retired"}
    records={r["id"]:r for r in data("corpus") if r["status"]!="retired"}
    forms={w["form"].casefold():i for i,w in lex.items()}
    shared=defaultdict(set)
    found=set()
    for rid,w in lex.items():
        for meaning in w["senses"]:
            shared[meaning.casefold()].add(rid)
        if w["family"]!="compound":
            continue
        form=w["form"].casefold()
        for i in range(1,len(form)):
            candidate=[forms.get(form[:i]),forms.get(form[i:])]
            if None not in candidate and candidate!=w["parts"]:
                found.add(rid)
    report=Path("generated/coverage.md").read_text(encoding="utf8")
    for rid in found:
        assert f"(elarin.md#{rid})" in report,rid
    for meaning,ids in shared.items():
        if len(ids)>1:
            assert f"- {meaning} — " in report,meaning
    for name in ("explain","transfer","specialist"):
        for t in data(name):
            assert all(i in lex for i in t["terms"])
            assert all(i in records for i in t["lines"])
            assert len(t["options"])==3 and len(set(t["options"]))==3
            if t["field"]=="Conversation" or "speakers" in t:
                assert len(t["speakers"])==len(t["lines"]),t["id"]
    print(f"Checked {len(found)} ambiguous boundaries and {sum(len(v)>1 for v in shared.values())} shared senses")


if __name__=="__main__":
    audit()
