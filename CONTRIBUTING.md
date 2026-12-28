# Contributing to Elarin

1. Search for the intended meaning and spelling first. Compare forms using Unicode NFC and case folding. Keep accents significant and preserve original case.
2. Assign a fresh stable ID. Use L for lexical entries, U for archival corpus records, D for new examples and G for rules. Cite source IDs in `sources`. A new example can cite an original inspiration. Use `origin: new` for the example itself.
3. Start with `proposed` or `unresolved`. In the lexicon, `parts: null` leaves structure open and `parts: []` treats an entry as atomic. List compound components in order. Document any spelling change in `spellingRule`. Keep distinct senses for homonyms.
4. Explain the proposal with a contrasting example in the grammar. Link rule IDs and examples in the data. Use one word ID and gloss per whitespace token after stripping surrounding ASCII punctuation. Leave uncertain literary readings open.
5. Run `python3 tools/check.py`. Review the affected examples aloud. Record owner decisions with date, alternatives, rationale, affected IDs and migration notes. Only accepted entries belong in a future learner dictionary. Retire superseded IDs and link replacements to them.

Classify new entries with `family` set to core, compound or unresolved. Link each compound to component IDs and use it in a glossed example. Rebuild the indexes, glyph samples and offline site with `python3 tools/reference.py && python3 tools/script.py && python3 tools/site_data.py`. Check with `python3 tools/check.py` and `node tests/keyboard.cjs`. With Playwright and local Chrome, run `python3 tests/site.py`.
