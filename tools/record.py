"""Generate offline word and sentence models using the eSpeak NG phoneme input."""
from hashlib import sha256
import ctypes as c
import json
import re
import subprocess
import sys
from pathlib import Path
import espeakng_loader
from speech import ipa
from workshop import readings

engine = c.CDLL(str(espeakng_loader.get_library_path()))
rate = engine.espeak_Initialize(2, 0, str(espeakng_loader.get_data_path()).encode(), 0)
if rate <= 0 or engine.espeak_SetVoiceByName(b"eo"):
    raise RuntimeError("eSpeak NG voice unavailable")
engine.espeak_SetParameter(1, 142, 0)
engine.espeak_SetParameter(3, 56, 0)
buffer = bytearray()


@c.CFUNCTYPE(c.c_int, c.POINTER(c.c_short), c.c_int, c.c_void_p)
def capture(data, count, events):
    if data and count:
        buffer.extend(c.string_at(data, 2*count))
    return 0


engine.espeak_SetSynthCallback(capture)


def phones(word):
    parts = ipa(word).strip("/").split(".")
    chunks = []
    for part in parts:
        syllable = part.strip("ˈ").replace("ɾ","*").replace("θ","T").replace("ʃ","S").replace("ai̯","aj")
        if "ˈ" in part or len(parts)==1:
            syllable = re.sub("[aeiou]",lambda m:"'"+m[0],syllable,count=1)
        chunks.append(syllable)
    return "".join(chunks).replace("**","*|*")


def synth(text):
    buffer.clear()
    phrase = re.sub(r"[a-zA-Z-]+",lambda m:"[["+phones(m[0])+"]]",text)
    payload = phrase.encode()
    if engine.espeak_Synth(payload, len(payload)+1, 0, 1, 0, 0x101, None, None):
        raise RuntimeError(text)
    if len(buffer) < rate//5 or not any(buffer):
        raise ValueError(f"silent rendering {text}")
    return bytes(buffer)


def export(name, data):
    path = Path("web/audio") / (name+".mp3")
    subprocess.run(["lame", "--silent", "-r", "-s", str(rate/1000),
                    "-m", "m", "-b", "56", "-", str(path)], input=data, check=True)


if __name__ == "__main__":
    Path("web/audio").mkdir(exist_ok=True)
    previous = {}
    if "--incremental" in sys.argv:
        previous = json.loads(Path("web/audio.json").read_text(encoding="utf8"))

    def render(rid, text):
        path = Path("web/audio") / (rid+".mp3")
        if rid in previous and path.exists() and previous[rid] == [text,sha256(path.read_bytes()).hexdigest()]:
            return
        export(rid, synth(text))

    if "--dialogues-only" not in sys.argv:
        for row in json.loads(Path("data/lexicon.json").read_text(encoding="utf8")):
            if row["status"] != "retired":
                render(row["id"], row["form"])
    corpus = {r["id"]:r["text"] for r in json.loads(Path("data/corpus.json").read_text())}
    scenes = json.loads(Path("data/dialogues.json").read_text())
    for rid in sorted({turn.split()[1] for scene in scenes for turn in scene["turns"]}):
        render(rid, corpus[rid])
    for scene in json.loads(Path("data/public-life.json").read_text(encoding="utf8")):
        for rid in [*scene["lines"],scene["extend"]]:
            render(rid, corpus[rid])
    for rid in readings():
        render(rid, corpus[rid])
    story = json.loads(Path("data/listening.json").read_text())["story"]
    pause = bytes(int(rate*.16)*2)
    text = " ".join(line["text"] for line in story)
    separated = Path("web/audio/separated.mp3")
    if not separated.exists() or previous.get("separated") != [text,sha256(separated.read_bytes()).hexdigest()]:
        export("separated",bytes(rate).join(
            pause.join(synth(word) for word in re.findall("[a-zA-Z-]+", line["text"]))
            for line in story))
    from listening import manifest
    Path("web/audio.json").write_text(manifest(),encoding="utf8")
