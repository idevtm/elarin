"""Run from the repository root with Python 3."""
from listening import manifest
from families import audit
from site_data import bundle
from course import check_course
from quantities import check_quantities
from speech import ipa
from script import verify
from reference import pages
import json
import re
import string
import sys
import unicodedata
from pathlib import Path


def require(ok, where, reason):
    if not ok:
        raise ValueError(f"{where}: {reason}")


def key(text):
    return unicodedata.normalize("NFC", text.casefold())


def strings(values):
    return isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values)


def read(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf8"))
    except ValueError as error:
        raise ValueError(f"{path}: {error}") from error


def source():
    brief = Path("Elarin-Codex-Handoff.md").read_bytes()
    path = "archive/sketch.md"
    raw = Path(path).read_bytes()
    require(raw == brief[brief.index(b"## 2. Source"):brief.index(b"## 3. What")],
            path, "section 2 differs from handoff")
    text = raw.decode()
    rows = re.findall(r"^\| ([ERC]\d+) \| (.*?) \| (.*?) \|$", text, re.M)
    expected = [f"{k}{i:02}" for k, n in zip("ERC", (15, 12, 10)) for i in range(1, n+1)]
    require([r[0] for r in rows] == expected, path, "unexpected source IDs or order")
    pairs = {k: (a, b) for k, a, b in rows}
    poem, translation, prose, english = re.findall(r"```text\n(.*?)\n```", text, re.S)
    for p in (poem, translation):
        require([len(s.splitlines()) for s in p.split("\n\n")] == [4, 4], path, "P01 stanzas")
    for p in (prose, english):
        require(p.count(". ") == 3 and p.endswith(".") and "\n" not in p, path, "T01 sentences")
    pairs.update(P01=(poem, translation), T01=(prose, english))
    return pairs


def index(name, rows, fields):
    path = f"data/{name}.json"
    require(isinstance(rows, list), path, "expected array")
    result = {}
    for i, row in enumerate(rows):
        require(isinstance(row, dict), path, f"invalid row {i}")
        rid = row.get("id")
        where = f"{path} {rid or i}"
        require(isinstance(rid, str) and rid.strip(), where, "missing ID")
        require(rid not in result, where, "duplicate ID")
        require(row.get("status") in ("unresolved", "proposed", "accepted", "retired"),
                where, "invalid status")
        for field in fields.split():
            require(isinstance(row.get(field), str) and row[field].strip(), where, f"invalid {field}")
        result[rid] = row
    return result


def compounds(lex):
    done = set()

    def visit(rid, stack):
        if rid in done:
            return
        where = f"data/lexicon.json {rid}"
        require(rid not in stack, where, "compound cycle")
        row = lex[rid]
        parts = row.get("parts")
        require(parts is None or strings(parts), where, "invalid parts")
        if row["kind"] == "compound":
            require(parts and len(parts) >= 2, where, "compound needs parts")
        for part in parts or []:
            require(part in lex, where, f"missing component {part}")
            visit(part, stack | {rid})
        if parts and row["status"] == "accepted":
            joined = "".join(lex[x]["form"] for x in parts)
            require(key(joined) == key(row["form"]) or str(row.get("spellingRule") or "").strip(),
                    where, "document spelling rule")
        done.add(rid)

    for rid in lex:
        visit(rid, set())


def check():
    pairs = source()
    lex = index("lexicon", read("data/lexicon.json"), "form kind")
    corpus = index("corpus", read("data/corpus.json"), "text english")
    rules = index("rules", read("data/rules.json"), "description")
    require(len(set(lex) | set(corpus) | set(rules)) == len(lex)+len(corpus)+len(rules),
            "data/", "duplicate ID across files")
    segments = {s: [f"{s}.{i+1}" for i in range(n)] for s, n in (("P01", 8), ("T01", 4))}
    refs = set(pairs).union(*segments.values())
    covered = []
    spellings = {}
    for name, records in (("lexicon", lex), ("corpus", corpus)):
        for rid, row in records.items():
            where = f"data/{name}.json {rid}"
            src = row.get("sources")
            require(strings(src) and set(src) <= refs, where, "invalid source reference")
            require(row.get("origin") == "new" or (row.get("origin") == "sketch" and src),
                    where, "invalid origin or missing sketch source")
            if name == "lexicon":
                senses = row.get("senses")
                require(strings(senses) and senses, where, "missing senses")
                require(not set(senses).intersection({"GEN", "LOC", "ALL", "PST", "FUT", "COP", "NEG", "Q"}),
                        where, "keep gloss abbreviations out of English senses")
                form = key(row["form"])
                if form in spellings:
                    print(f"Warning {where}: same spelling as {spellings[form]}")
                spellings[form] = rid
                if row["kind"] == "root" or any(s.startswith(("C", "R")) for s in src):
                    if row["origin"] == "sketch":
                        require(len(src) == 1 and pairs.get(src[0]) == (row["form"], senses[0]),
                                where, "source vocabulary differs")
                        covered.extend(src)
                continue
            if row["origin"] == "sketch":
                require(len(src) == 1 and pairs.get(src[0]) == (row["text"], row["english"]),
                        where, "source text or translation differs")
                if src[0] in segments:
                    require(row.get("segments") == segments[src[0]], where, "segment IDs differ")
                covered.extend(src)
            links = row.get("rules", [])
            require(strings(links) and set(links) <= rules.keys(), where, "unknown rule")
            accepted = row["status"] == "accepted"
            if accepted or "words" in row or "gloss" in row:
                words, gloss = row.get("words"), row.get("gloss")
                tokens = [key(t.strip(string.punctuation)) for t in row["text"].split()]
                require(strings(words) and strings(gloss) and len(words) == len(gloss) == len(tokens),
                        where, "token/gloss alignment")
                for token, word in zip(tokens, words):
                    require(word in lex and key(lex[word]["form"]) == token, where, f"unknown token {token}")
                if accepted:
                    require(all(lex[w]["status"] == "accepted" for w in words)
                            and all(rules[g]["status"] == "accepted" for g in links),
                            where, "unaccepted word or rule")
    require(sorted(covered) == sorted(pairs), "data/", "missing or repeated source items")
    check_course(lex)
    check_quantities(corpus)
    compounds(lex)
    audit(lex, corpus)
    for entry in lex.values():
        ipa(entry["form"])
    for form, expected in {"Elarin": "/e.ˈla.ɾin/", "Vaelen": "/va.ˈe.len/",
                           "Ai": "/ai̯/", "a-i": "/ˈa.i/", "thira": "/ˈθi.ɾa/",
                           "eshal": "/ˈe.ʃal/"}.items():
        require(ipa(form) == expected, form, "reading mismatch")
    for bad in ("hi", "stran", "ae-", "bai"):
        try:
            ipa(bad)
        except ValueError:
            continue
        raise ValueError(f"invalid spelling passed: {bad}")
    grammar = Path("docs/grammar.md").read_text(encoding="utf8")
    for rid, row in rules.items():
        where = f"data/rules.json {rid}"
        require(row["description"] == f"docs/grammar.md#{rid}" and f'id="{rid}"' in grammar,
                where, "missing rule anchor")
        examples = row.get("examples")
        require(strings(examples) and examples and set(examples) <= (lex.keys() | corpus.keys()),
                where, "invalid example")
    for i in range(1, 9):
        require(f"G{i:02}" in rules, "data/rules.json", f"missing G{i:02}")
        if i <= 5:
            require(f"D{i:02}" in corpus, "data/corpus.json", f"missing D{i:02}")
    require("althéa" in json.loads(json.dumps(corpus, ensure_ascii=False))["U16"]["text"],
            "data/corpus.json U16", "accent lost")
    edition = Path("docs/parallel.md").read_text(encoding="utf8")
    for group, ids in segments.items():
        def split_source(text):
            if group == "P01":
                return [line for line in text.splitlines() if line]
            return [s + "." for s in text[:-1].split(". ")]

        original, translation = map(split_source, pairs[group])
        for sid, source_text, english in zip(ids, original, translation):
            versions = [r for r in corpus.values() if r["sources"] == [sid]]
            require(len(versions) == 1, sid, "expected one teaching version")
            row = versions[0]
            cells = [sid, source_text, english, row["text"], " · ".join(row["gloss"]), row["english"]]
            require("|" + "|".join(cells) + "|" in edition, sid, "parallel edition differs")
    verify(list(corpus.values()), list(lex.values()))
    require(Path("web/data.js").read_text(encoding="utf8") == bundle(), "web/data.js", "run python3 tools/site_data.py")
    require(Path("web/audio.json").read_text(encoding="utf8")==manifest(), "web/audio", "stale recording or transcription")
    output = pages(lex.values(), corpus.values())
    require(output == pages(reversed(list(lex.values())), corpus.values()), "generated/", "unstable order")
    for path, text in output.items():
        require(Path(path).read_bytes() == text.encode(), path, "run python3 tools/reference.py")
    unresolved = sum(r["origin"] == "sketch" and r["status"] == "unresolved" for r in corpus.values())
    print("15 expressions, 12 roots, 10 constructed words, 8 poem lines, 4 prose sentences")
    print(f"{len(lex)} entries, {len(corpus)} corpus records ({unresolved} unresolved archival), {len(rules)} rules")


def fixtures():
    for case in read("tests/fixtures.json"):
        try:
            compounds(index("lexicon", case["rows"], "form kind"))
        except ValueError as error:
            if case["error"] and str(error).endswith(case["error"]):
                continue
            raise
        require(not case["error"], "tests/fixtures.json", f"missed {case['error']}")
    print("Compound and ID fixtures passed")


if __name__ == "__main__":
    try:
        check()
        fixtures()
    except (ValueError, OSError, KeyError) as error:
        sys.exit(str(error))
