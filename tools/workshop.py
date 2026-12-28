"""Generate parallel exercises with a prompt-only edition for reader trials."""
from pathlib import Path
import json


from specialties import register


GROUPS = {
    "explain": ("Explain it in your own words", "Explain what you inferred from each passage and what remains uncertain."),
    "specialist": ("Field cases", "Describe the observation, request or decision. Contrast the two closest meanings and identify what the speaker leaves open."),
    "transfer": ("Words in context", "Retell each exchange, summarize the argument or act on the note. Explain which sense of each ambiguous word fits."),
}


def collections():
    return {key: json.loads(Path("data",key+".json").read_text(encoding="utf-8")) for key in GROUPS}


def readings():
    for tasks in collections().values():
        for task in tasks:
            yield from task["lines"]


def workshop_pages(records,lex):
    files={}
    seen=set()
    for name,tasks in collections().items():
        title,task_note=GROUPS[name]
        prompts=["# "+title, "", "Use the [Elarin index](elarin.md) and [grammar](../docs/grammar.md). "+
                 task_note+f" Compare with the [models]({name}-key.md) afterward.", ""]
        answers=["# One reading of each passage", "", "Check the explanation against the words and grammar. Other formulations can work.", ""]
        for task in tasks:
            sid=task["id"]
            if sid in seen or len(task["lines"])<2 or len(set(task["options"]))!=3 or task["correct"] not in range(3):
                raise ValueError(f"{sid} invalid workshop task")
            seen.add(sid)
            prompts.extend([f'## {sid} · {task["field"]}',""])
            answers.extend([f'## {sid} · {task["title"]}',"",task["model"],""])
            if (task["field"]=="Conversation" or "speakers" in task) and (len(task.get("speakers",""))!=len(task["lines"]) or set(task["speakers"])!={"A","B"}):
                raise ValueError(f"{sid} check speaker labels")
            for i,rid in enumerate(task["lines"]):
                r=records[rid]
                if not r.get("words") or not r.get("rules"):
                    raise ValueError(f"{sid} missing annotations {rid}")
                speaker=task["speakers"][i]+" · " if task.get("speakers") else ""
                prompts.append(f'> {speaker}{r["text"]}<br>')
                answers.append(f'- [{rid}](examples.md#{rid.lower()}--new) {r["english"]}')
            if task.get("terms"):
                answers.append("")
                answers.append("Related words · "+" · ".join(f'[{lex[wid]["form"]}](elarin.md#{wid})' for wid in task["terms"]))
            prompts.append("")
            answers.append("")
        files[f"generated/{name}.md"]="\n".join(prompts)
        files[f"generated/{name}-key.md"]="\n".join(answers)
    return files | register(lex, records)
