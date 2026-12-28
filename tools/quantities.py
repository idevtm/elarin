"""Cross-check G23–26 against independently specified teaching values."""
from datetime import date, time


def number(value):
    if not 0 <= value <= 9999:
        raise ValueError(value)
    digits = "nil ena tu san kar lem sil nav oru nel".split()
    parts = []
    for scale, label in ((1000, "milen"), (100, "saten"), (10, "ten")):
        multiple, value = divmod(value, scale)
        if multiple > 1:
            parts.append(digits[multiple])
        if multiple:
            parts.append(label)
    if value or not parts:
        parts.append(digits[value])
    return " ".join(parts)


def clock(t):
    return f"tirael {number(t.hour)} saren {number(t.minute)}"


def calendar(d):
    return f"soran {number(d.year)} larun {number(d.month)} sul {number(d.day)}"


def check_quantities(corpus):
    expected = {
        "D75": (number(23), "twenty-three"),
        "D88": (calendar(date(2026, 12, 28)), "December 28, 2026"),
        "D89": (clock(time(13, 24)), "13:24"),
        "D91": (number(15) + " liraun", "fifteen"),
        "D92": (number(28) + " liraun", "twenty-eight"),
        "D102": (clock(time(9, 5)), "09:05"),
    }
    for rid, hour, minute in ((3227,7,9),(3228,7,9),(3229,9,7),(3230,9,7),(3231,6,0),(3232,6,4)):
        expected[f"D{rid}"] = (clock(time(hour,minute)), f"{hour:02}:{minute:02}")
    for rid, hour, minute in ((10241,9,30),(10252,18,0),(10260,8,0),(10261,9,0),(10271,6,7),(10272,7,6)):
        expected[f"D{rid}"] = (clock(time(hour,minute)).removesuffix(" saren nil"), f"{hour:02}:{minute:02}")
    expected["D22356"]=(clock(time(7,9)), "07:09")
    expected["D22357"]=(clock(time(9,7)), "09:07")
    for rid, (text, english) in expected.items():
        row = corpus[rid]
        if text not in row["text"].lower() or english not in row["english"]:
            raise ValueError(f"data/corpus.json {rid}: expected {text} and {english}")
    if len({number(i) for i in range(10000)}) != 10000:
        raise ValueError("G23 number spellings collide")
