"""Generate parallel exercises with a prompt-only edition for reader trials."""
from pathlib import Path
import json


def collections():
    return {"explain": json.loads(Path("data/explain.json").read_text(encoding="utf-8"))}


def readings():
    for tasks in collections().values():
        for task in tasks:
            yield from task["lines"]


def workshop_pages(records,lex):
    files={}
    seen=set()
    for name,tasks in collections().items():
        prompts=["# Explain it in your own words", "",
                 "Use the [Elarin index](elarin.md) and [grammar](../docs/grammar.md). Explain what you inferred from each passage and what remains uncertain. Compare your reading with the [models](explain-key.md) afterward.", ""]
        answers=["# One reading of each passage", "", "Check the explanation against the words and grammar. Other formulations can work.", ""]
        for task in tasks:
            sid=task["id"]
            if sid in seen or len(task["lines"])<2 or len(set(task["options"]))!=3 or task["correct"] not in range(3):
                raise ValueError(f"{sid} invalid workshop task")
            seen.add(sid)
            prompts.extend([f'## {sid} · {task["field"]}',""])
            answers.extend([f'## {sid} · {task["title"]}',"",task["model"],""])
            for rid in task["lines"]:
                r=records[rid]
                if not r.get("words") or not r.get("rules"):
                    raise ValueError(f"{sid} missing annotations {rid}")
                prompts.append(f'> {r["text"]}<br>')
                answers.append(f'- [{rid}](examples.md#{rid.lower()}--new) {r["english"]}')
            if task.get("terms"):
                answers.append("")
                answers.append("Related words · "+" · ".join(f'[{lex[wid]["form"]}](elarin.md#{wid})' for wid in task["terms"]))
            prompts.append("")
            answers.append("")
        files[f"generated/{name}.md"]="\n".join(prompts)
        files[f"generated/{name}-key.md"]="\n".join(answers)
    return files
