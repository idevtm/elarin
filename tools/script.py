"""Experimental script. Each polyline represents one pen stroke."""
import json
import random
import sys
from pathlib import Path
from xml.etree import ElementTree

ROWS = json.loads(Path("script/glyphs.json").read_text(encoding="utf8"))
GLYPHS = {r["id"]: r for r in ROWS}
ALPHA, SYLL = ({r["value"]: r["id"] for r in ROWS if r["id"].startswith(p)} for p in "AS")
SAMPLES = ["e la rin", "se lai", "va e len", "sol mir"]


def encode(text):
    result = []
    for c in text:
        if c == "^" or c.lower() not in ALPHA or c not in (c.lower(), c.lower().upper()):
            raise ValueError(f"unsupported character {c!r}")
        if c.isupper():
            result.append(ALPHA["^"])
        result.append(ALPHA[c.lower()])
    return result


def decode(ids):
    text = ""
    capital = False
    for gid in ids:
        if gid not in GLYPHS or not gid.startswith("A"):
            raise ValueError(f"unknown alphabet ID {gid}")
        value = GLYPHS[gid]["value"]
        if capital and not value.isalpha():
            raise ValueError("case mark needs a letter")
        if value == "^":
            capital = True
        else:
            text += value.upper() if capital else value
            capital = False
    if capital:
        raise ValueError("trailing case mark")
    return text


def strokes(gid, rough=False):
    rng = random.Random(gid)
    for line in GLYPHS[gid]["strokes"]:
        if rough:
            yield [(x + .14*(5-y) + rng.uniform(-.45, .45), y + rng.uniform(-.45, .45))
                   for x, y in line]
        else:
            yield line


def ink(gid, size, rough):
    pixels = set()
    for stroke in strokes(gid, rough):
        for (x, y), (u, v) in zip(stroke, stroke[1:]):
            for n in range(101):
                pixels.add((round((x+(u-x)*n/100)*size/10), round((y+(v-y)*n/100)*size/10)))
    return frozenset(pixels)


def plate():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="920" viewBox="0 0 920 920">',
           '<rect width="920" height="920" fill="#faf6ea"/>',
           '<g fill="#183d40" font-family="system-ui, sans-serif">']

    def label(x, y, text, size=15):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{text}</text>')

    def draw(ids, x, y, scale, rough=False):
        color = "#aa4b31" if rough else "#183d40"
        for gid in ids:
            for stroke in strokes(gid, rough):
                points = " ".join(f"{x+a*scale:.2f},{y+b*scale:.2f}" for a,b in stroke)
                svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" '
                           f'stroke-width="{scale*.77}" stroke-linejoin="round" stroke-linecap="round"/>')
            x += 11*scale

    label(32, 46, "Elarin   /   Writing study", 29)
    label(32, 79, "01    Alphabet     ·     Read from left to right. The caret marks a capital.")
    for i, (value, gid) in enumerate(ALPHA.items()):
        x, y = 32 + 96*(i%9), 99 + 85*(i//9)
        draw([gid], x, y, 4)
        label(x, y+59, gid+"  "+{" ":"space","\n":"break"}.get(value,value), 13)
    label(32, 465, "02    Syllable trial     ·     Nine sample signs", 17)
    for i, (value, gid) in enumerate(SYLL.items()):
        draw([gid], 32+96*i, 480, 4)
        label(32+96*i, 540, gid+"  "+value, 13)
    label(32, 596, "03    Same words     ·     Regular, simulated quick pen, 12 px", 17)
    label(176, 635, "Alphabet")
    label(550, 635, "Syllable signs")
    for j, sample in enumerate(SAMPLES):
        word = sample.replace(" ", "")
        y = 649 + 65*j
        label(32, y+23, word)
        for x, ids in [(176, encode(word)), (550, [SYLL[s] for s in sample.split()])]:
            draw(ids, x, y, 2.4)
            draw(ids, x+179, y, 2.4, True)
            draw(ids, x, y+33, 1.2)
    return "\n".join(svg+["</g></svg>", ""])


def artifacts(corpus):
    examples = {r["id"]: encode(r["text"]) for r in corpus}
    passages = {}
    current = None
    for line in Path("docs/blind.md").read_text(encoding="utf8").splitlines():
        if line.startswith("## "):
            current = line.split()[1]
            if current in passages:
                raise ValueError(f"duplicate passage {current}")
            passages[current] = []
        elif line.startswith("> "):
            passages[current].append(line[2:].rstrip())
    for name in ("B01", "B02"):
        if len(passages[name]) != 3:
            raise ValueError(f"expected three lines in {name}")
        text = "\n".join(passages[name])
        examples[name] = encode(text)
        if decode(examples[name]) != text:
            raise ValueError(f"script mismatch {name}")
    for sample in SAMPLES:
        examples[sample] = [SYLL[s] for s in sample.split()]
    return {"script/examples.json": json.dumps(examples, indent=2)+"\n", "script/plate.svg": plate()}


def verify(corpus, lex):
    if len(GLYPHS) != len(ROWS) or len(ALPHA)+len(SYLL) != len(ROWS):
        raise ValueError("duplicate glyph")
    for invalid in ([ALPHA["^"]], [ALPHA["^"], ALPHA["."]], ["S01"], ["A99"]):
        try:
            decode(invalid)
        except ValueError:
            continue
        raise ValueError(f"invalid sequence passed {invalid}")
    for size in (12, 16):
        for rough in (False, True):
            for table in (ALPHA, SYLL):
                seen = {}
                for char, gid in table.items():
                    if char.isspace():
                        continue
                    mask = ink(gid, size, rough)
                    if not mask or mask in seen:
                        raise ValueError(f"{gid} ink collides with {seen.get(mask)}")
                    seen[mask] = gid
    for text in [r["text"] for r in corpus]+[w["form"] for w in lex]+["Éla, Ri-na! 0123456789.\n"]:
        if decode(encode(text)) != text:
            raise ValueError(f"script mismatch {text}")
    outputs = artifacts(corpus)
    for name, ids in json.loads(outputs["script/examples.json"]).items():
        if name in SAMPLES:
            if " ".join(GLYPHS[i]["value"] for i in ids) != name:
                raise ValueError(f"incorrect syllables {name}")
        elif encode(decode(ids)) != ids:
            raise ValueError(f"unstable script IDs {name}")
    ElementTree.fromstring(outputs["script/plate.svg"])
    for path, data in outputs.items():
        if Path(path).read_bytes() != data.encode():
            raise ValueError(f"{path}: run python3 tools/script.py")
    print(f"Script passed for {len(corpus)} corpus records and {len(lex)} words")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(" ".join(encode(" ".join(sys.argv[1:]))))
    else:
        for path, data in artifacts(json.loads(Path("data/corpus.json").read_text())).items():
            Path(path).write_text(data, encoding="utf8")
