"""Generate an evidence index for the dictionary and flag review candidates."""
from collections import Counter, defaultdict
from speech import ipa


def review(entries, examples):
    words = {r["id"]:r for r in entries if r["status"]!="retired"}
    forms = defaultdict(list)
    senses = defaultdict(list)
    occurrences = defaultdict(set)
    readings = defaultdict(list)
    counts = Counter()
    for rid,row in words.items():
        f = row["form"].casefold()
        forms[f].append(rid)
        readings[ipa(f)].append(rid)
        for sense in row["senses"]:
            senses[sense.casefold()].append(rid)
        counts[row["family"],row["status"]] += 1
    for row in examples:
        if row["status"]!="retired":
            for wid in row.get("words",[]):
                occurrences[wid].add(row["id"])
    report = ["# Vocabulary coverage","",
              "Each active ID counts once. Context means a linked, analyzed corpus example. A standalone gloss or a substring match does not count. Many examples share a teaching frame. This measures editorial coverage, not learner comprehension.","",
              "|Family|Accepted|Proposed|Unresolved|With context|","|---|---:|---:|---:|---:|"]
    for family in ("core","compound","unresolved"):
        used = sum(1 for rid,row in words.items() if row["family"]==family and occurrences[rid])
        report.append(f'|{family}|{counts[family,"accepted"]}|{counts[family,"proposed"]}|{counts[family,"unresolved"]}|{used}|')
    report.extend(["","## Competing boundaries","",
                   "The analysis in the dictionary controls the reading. Other possible splits are lookups for editorial review. A matching string does not establish a derivation.","",
                   "|Entry|Listed components|Other matches|","|---|---|---|"])
    for rid,row in sorted(words.items()):
        if row["family"]!="compound":
            continue
        form = row["form"].casefold()
        matches = [(a,b) for i in range(1,len(form)) for a in forms.get(form[:i],())
                   for b in forms.get(form[i:],()) if [a,b]!=row["parts"]]
        def describe(parts):
            return " + ".join(words[k]["form"] for k in parts)
        if matches:
            report.append(f'|[{form}](elarin.md#{rid})|{describe(row["parts"])}|{", ".join(map(describe,matches))}|')
    for title, groups in [("Shared English senses",senses),("Shared readings",readings)]:
        report.extend(["",f"## {title}",""])
        duplicates = [(k,v) for k,v in sorted(groups.items()) if len(v)>1]
        if not duplicates:
            report.append("None.")
        for k,ids in duplicates:
            report.append(f'- {k} — '+", ".join(f'[{words[i]["form"]}](elarin.md#{i})' for i in ids))
    return "\n".join(report)+"\n"
