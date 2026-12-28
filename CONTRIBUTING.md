# Contributing to Elarin

1. Search for the intended meaning and spelling first. Compare forms using Unicode NFC and case folding. Keep accents significant and preserve original case.
2. Assign a fresh stable ID. Use L for lexical entries, U for archival corpus records, D for new examples and G for rules. Cite source IDs in `sources`. A new example can cite an original inspiration. Use `origin: new` for the example itself.
3. Start with `proposed` or `unresolved`. In the lexicon, `parts: null` leaves structure open and `parts: []` treats an entry as atomic. List compound components in order. Document any spelling change in `spellingRule`. Keep distinct senses for homonyms.
4. Explain the proposal with a contrasting example in the grammar. Link rule IDs and examples in the data. Use one word ID and gloss per whitespace token after stripping surrounding ASCII punctuation. Leave uncertain literary readings open.
5. Run `python3 tools/check.py`. Review the affected examples aloud. Record owner decisions with date, alternatives, rationale, affected IDs and migration notes. Only accepted entries belong in a future learner dictionary. Retire superseded IDs and link replacements to them.

Classify new entries with `family` set to core, compound or unresolved. Link each compound to component IDs and use it in a glossed example. Rebuild the indexes, glyph samples and offline site with `python3 tools/reference.py && python3 tools/script.py && python3 tools/site_data.py`. Check with `python3 tools/check.py` and `node tests/keyboard.cjs`. With Playwright and local Chrome, run `python3 tests/site.py`.

For the listening library use Python 3.12 with `espeakng-loader==0.2.4`, the LAME encoder and mpg123. Run `python3 tools/record.py` from the repository root before checking changed headwords. It rebuilds the phonetic MP3s and manifest while preserving the separately recorded `tea.mp3`. If the story changes, update that recording and check it against the text before regenerating. Rebuild the web data after editing any learning materials. Run `python3 tests/audio.py` to decode all recordings.

Edit `data/tutor.json` for direct exchanges, `data/practice.json` for question patterns and `data/slots.json` for their permitted substitutions. Run `node tests/tutor.cjs` after rebuilding the studio. For a vocabulary-only change, `python3 tools/record.py --incremental` reuses intact audio when the spelling is unchanged. Use a full rebuild for pronunciation changes.

For the anthology, place new lines and their analyses in `data/corpus.json`. Reference their IDs from `data/anthology.json`, with optional speaker labels and an instrumental stem name in `web/music`. Regenerate the reader, annotated edition and offline bundle. Keep the blind edition free of English interpretations. Document any alternate compound splits in G34.
