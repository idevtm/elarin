"""Cross-check the listening library against spelling, transcripts and audio files."""
from hashlib import sha256
import json
from pathlib import Path
import string
from workshop import readings


def manifest():
    def read(name):
        return json.loads(Path("data",name+".json").read_text(encoding="utf8"))

    lex = {r["id"]:r["form"] for r in read("lexicon") if r["status"]!="retired"}
    forms = {s.lower() for s in lex.values()}
    listen = read("listening")
    for left,right in listen["pairs"]:
        if left==right or left not in lex or right not in lex:
            raise ValueError(f"invalid listening pair {left} / {right}")
    story = " ".join(line["text"] for line in listen["story"])
    for token in story.split():
        if token.lower().strip(string.punctuation) not in forms:
            raise ValueError(f"unlisted story word {token}")
    corpus = {r["id"]:r["text"] for r in read("corpus")}
    for scene in read("dialogues"):
        for turn in scene["turns"]:
            rid = turn.split()[1]
            lex[rid] = corpus[rid]
    for scene in read("public-life"):
        for rid in [*scene["lines"],scene["extend"]]:
            lex[rid] = corpus[rid]
    lex.update({rid:corpus[rid] for rid in readings()})
    lex.update(tea=story,separated=story)
    folder=Path("web/audio")
    if set(lex)!={p.stem for p in folder.glob("*.mp3")}:
        raise ValueError("audio file inventory differs from dictionary and dialogue IDs")
    records={}
    for rid,text in sorted(lex.items()):
        data=(folder/(rid+".mp3")).read_bytes()
        if len(data)<500:
            raise ValueError(f"short recording {rid}")
        records[rid]=[text,sha256(data).hexdigest()]
    return json.dumps(records,ensure_ascii=False,indent=2)+"\n"
