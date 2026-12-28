"""Check the self-study materials without embedding answers in the prompts."""
from datetime import date, time
from pathlib import Path
import re
import string

from quantities import calendar, clock
from script import decode, encode


def numbered(text, count, label):
    rows = re.findall(r"^(\d+)\. (.+)$", text, re.M)
    if [int(n) for n, _ in rows] != list(range(1, count + 1)):
        raise ValueError(f"{label}: missing or reordered exercise")
    return [s for _, s in rows]


def check_course(lex):
    forms = {w["form"].lower() for w in lex.values() if w["status"] != "retired"}
    course, test, key = [Path(f"docs/{name}.md").read_text(encoding="utf8")
                         for name in ("course", "transfer", "answers")]
    main, final = key.split("## Transfer")
    for title, prompts, answers, n in (("course", course, main, 16), ("transfer", test, final, 6)):
        for i, (q, a) in enumerate(zip(numbered(prompts, n, title), numbered(answers, n, "key")), 1):
            if q.startswith("*") == a.startswith("*"):
                raise ValueError(f"{title} {i}: expected a single Elarin side")
    for name, text in (("course", course), ("transfer", test), ("answers", key)):
        samples = re.findall(r"(?<!\*)\*([^*\n]+)\*(?!\*)", text)
        samples += re.findall(r"^> (.+)$", text, re.M)
        samples += re.findall(r"^\|\d+\|([^|]+)\|$", text, re.M)
        for sample in samples:
            for word in sample.split():
                if word.lower().strip(string.punctuation) not in forms:
                    raise ValueError(f"docs/{name}.md: unknown word {word}")
            if decode(encode(sample)) != sample:
                raise ValueError(f"docs/{name}.md: script mismatch {sample}")
    for text, expected in ((course, clock(time(23, 57))), (main, clock(time(7, 9))),
                           (test, clock(time(13, 57))),
                           (final, calendar(date(2029, 3, 17)) + " " + clock(time(23, 7)))):
        if expected not in text.lower():
            raise ValueError(f"course date or time mismatch: {expected}")
    print("Course passed for 16 lesson items and 6 transfer prompts")
