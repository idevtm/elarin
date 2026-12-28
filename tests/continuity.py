"""Check historical teaching materials, meanings, pronunciations and references."""
import json
from pathlib import Path
import re
import subprocess
import string
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from speech import ipa


def baseline(path):
    return subprocess.check_output(["git","show","v1.0.0:"+path]).decode("utf-8")


def current(path):
    return Path(path).read_text(encoding="utf-8")


def rule_text(text):
    return {match[1]:line for line in text.splitlines() if (match:=re.search(r'id="(G\d+)"',line))}


def audit():
    for path in ["docs/course.md","docs/transfer.md","docs/answers.md","data/first-steps.json",
                 "data/dialogues.json","data/trials.json","data/listening.json","script/glyphs.json"]:
        if baseline(path)!=current(path):
            raise ValueError(f"{path} differs from the v1 learning materials")
    previous=rule_text(baseline("docs/grammar.md"))
    active=rule_text(current("docs/grammar.md"))
    if len(previous)!=36 or any(active.get(k)!=line for k,line in previous.items()):
        raise ValueError("Check changes to G01–36")
    original=json.loads(baseline("web/data.js").removeprefix("const DATA=").strip().removesuffix(";"))
    now=json.loads(current("web/data.js").removeprefix("const DATA=").strip().removesuffix(";"))
    if now["lessons"]!=original["lessons"]:
        raise ValueError("Bundled lesson text or key changed")
    old={w["form"].casefold():w for w in original["words"]}
    by_form={}
    for w in now["words"]:
        by_form.setdefault(w["form"].casefold(),[]).append(w)
    samples=[]
    for path in ["docs/course.md","docs/answers.md","docs/transfer.md"]:
        text=current(path)
        samples+=re.findall(r"(?<!\*)\*([^*\n]+)\*(?!\*)",text)
        samples+=re.findall(r"^> (.+)$",text,re.M)
        samples+=re.findall(r"^\|\d+\|([^|]+)\|$",text,re.M)
    tokens={word.strip(string.punctuation).casefold() for line in samples for word in line.split()}
    for token in tokens:
        if token not in old or by_form.get(token)!=[old[token]] or ipa(token)!=old[token]["ipa"]:
            raise ValueError(f"Check meaning, identity or pronunciation of {token}")
    old_audio=json.loads(baseline("web/audio.json"))
    new_audio=json.loads(current("web/audio.json"))
    if any(new_audio.get(old[t]["id"])!=old_audio[old[t]["id"]] for t in tokens):
        raise ValueError("Review modified pronunciation clips")
    print(f"Eight lessons, prompts, keys, G01–36 and {len(tokens)} distinct teaching words match v1.0.0")


if __name__=="__main__":
    audit()
