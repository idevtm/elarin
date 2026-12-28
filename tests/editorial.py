"""Cross-check repeated lexical, clause and audio evidence before a checkpoint."""
from collections import Counter
import json
from pathlib import Path
import re
import string
import unicodedata


def read(name):
    return json.loads(Path("data",name+".json").read_text(encoding="utf-8"))


def key(s):
    return unicodedata.normalize("NFC",s).casefold()


def review():
    words = {r["id"]:r for r in read("lexicon") if r["status"]!="retired"}
    index = {}
    counts = Counter()
    for rid,row in words.items():
        f=key(row["form"])
        if f in index and set(words[index[f]]["senses"]) & set(row["senses"]):
            raise ValueError(f"{rid} duplicates a spelling and sense")
        index[f]=rid
        if row.get("synonym"):
            other=words[row["synonym"]]
            if other.get("synonym")!=rid or not set(row["senses"]) & set(other["senses"]):
                raise ValueError(f"{rid} synonym link needs checking")
        if row["family"]=="compound":
            parts=[key(words[w]["form"]) for w in row["parts"]]
            if any(a[-1]+b[0] in ("ai","th","sh") for a,b in zip(parts,parts[1:])) and not row.get("spellingRule"):
                raise ValueError(f"{rid} unreviewed sound boundary")
    for row in read("corpus"):
        if row["status"] not in ("proposed","accepted"):
            continue
        rid=row["id"]
        text=key(row["text"])
        if re.search(r"\b(ka es|ne ra|ne lu|nu tei|tei nu|nu ne|tei ne|li ka|li vai|li mae|li senu|li meka)\b",text):
            raise ValueError(f"{rid} check question, aspect or negation order")
        for t,wid in zip(text.split(),row["words"]):
            if t.strip(string.punctuation)!=key(words[wid]["form"]):
                raise ValueError(f"{rid} stale word reference {wid}")
            if words[wid]["family"]=="compound" and len(row["words"])>1:
                counts[wid]+=1
    missing=[k for k,w in words.items() if w["family"]=="compound" and not counts[k]]
    if missing:
        raise ValueError(f"Missing compound contexts {missing[:10]}")
    if len(index)!=len(words):
        raise ValueError("Check ambiguous spellings before distribution")
    print(f"{len(index)} distinct spellings and {len(counts)} contextual formations passed")


if __name__=="__main__":
    review()
