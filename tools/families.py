"""Count only distinct, documented formations."""
from collections import Counter
from native import native, latin


def audit(lex, corpus):
    used = {wid for row in corpus.values() if row.get("status") != "retired"
            for wid in row.get("words", [])}
    totals = Counter()
    for rid,row in lex.items():
        if row["status"] == "retired":
            continue
        category = row["family"]
        if category not in ("core", "compound", "unresolved"):
            raise ValueError(f"{rid} invalid family")
        if (row["kind"] == "compound") != (category == "compound"):
            raise ValueError(f"{rid} incorrect compound classification")
        if category == "compound":
            if rid not in used:
                raise ValueError(f"{rid} lacks a contextual example")
            joined = "".join(lex[x]["form"] for x in row["parts"])
            if row["form"].lower() != joined.lower() and not row.get("spellingRule"):
                raise ValueError(f"{rid} undocumented boundary")
        if latin(native(row["form"])) != row["form"]:
            raise ValueError(f"{rid} native conversion")
        totals[row["status"], category] += 1
    for row in corpus.values():
        if latin(native(row["text"])) != row["text"]:
            raise ValueError(f'{row["id"]} native conversion')
    for status in ("proposed", "accepted", "unresolved"):
        print(status, *(f"{family}={totals[status,family]}" for family in ("core","compound","unresolved")))
