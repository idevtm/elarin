"""Validate the public-life tasks and build a blind packet and separate key."""
import json
from pathlib import Path


def scenes():
    return json.loads(Path("data/public-life.json").read_text(encoding="utf-8"))


def public_pages(records):
    packet=["# Elarin in public","", "Read each passage and choose the best answer. Say which words led you there. For an interview, take one part, then switch. Check the [key](public-key.md) afterward.", ""]
    key=["# Public life · answer key", "", "Check the meaning against the text. An English article can differ without changing the answer.", ""]
    expected={(topic,kind) for topic in ("Education","Civic life","Work","Travel")
              for kind in ("Instructions","Notice","Interview")}
    ids=set()
    lines=set()
    for scene in scenes():
        sid=scene["id"]
        pair=scene["topic"],scene["kind"]
        if sid in ids or pair not in expected:
            raise ValueError(f"{sid} repeated or unexpected task")
        expected.remove(pair)
        ids.add(sid)
        options=scene["options"]
        if len(options)!=3 or len(set(options))!=3 or scene["correct"] not in range(len(options)):
            raise ValueError(f"{sid} invalid answer key")
        if not 3<=len(scene["lines"])<=4 or (scene["kind"]=="Interview" and len(scene["lines"])!=4):
            raise ValueError(f"{sid} wrong passage length")
        header=f'## {sid} · {scene["title"]}'
        packet.extend([header,"", " · ".join(pair), ""])
        key.extend([header,"",f'**{options[scene["correct"]]}**. {scene["clue"]}',""])
        for i,rid in enumerate(scene["lines"]):
            if rid in lines:
                raise ValueError(f"{rid} reused line in {sid}")
            lines.add(rid)
            line=records[rid]
            if not line.get("words") or not line.get("rules"):
                raise ValueError(f"{rid} missing reading evidence")
            speaker="AB"[i%2]+" · " if pair[1]=="Interview" else ""
            packet.append("> "+speaker+line["text"]+"<br>")
            key.append(f'- [{rid}](examples.md#{rid.lower()}--new) {line["english"]}')
        packet.extend(["",scene["question"],""])
        packet.extend(f'- {k}. {s}' for k,s in zip("ABC",options))
        extra=records[scene["extend"]]
        if extra["id"] in lines or not extra["rules"] or not extra["words"]:
            raise ValueError(f"{sid} invalid production exercise")
        lines.add(extra["id"])
        packet.extend(["","**Your turn** · "+scene["cue"],""])
        key.extend(["", f'**Model** · [{extra["id"]}](examples.md#{extra["id"].lower()}--new) {extra["text"]} — {extra["english"]}'])
        key.append("")
    if expected:
        raise ValueError(f"Missing exercise {expected}")
    return {"generated/public-life.md":"\n".join(packet),"generated/public-key.md":"\n".join(key)}
