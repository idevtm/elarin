# Contributing to Elarin

1. Search for the intended meaning and spelling first. Compare forms using Unicode NFC and case folding. Keep accents significant and preserve original case.
2. Assign a fresh stable ID. Use L for lexical entries, U for archival corpus records, D for new examples and G for rules. Cite source IDs in `sources`. A new example can cite an original inspiration. Use `origin: new` for the example itself.
3. Start with `proposed` or `unresolved`. In the lexicon, `parts: null` leaves structure open and `parts: []` treats an entry as atomic. List compound components in order. Document any spelling change in `spellingRule`. Keep distinct senses for homonyms.
4. Explain the proposal with a contrasting example in the grammar. Link rule IDs and examples in the data. Use one word ID and gloss per whitespace token after stripping surrounding ASCII punctuation. Leave uncertain literary readings open.
5. Run `python3 tools/check.py`. Review the affected examples aloud. Record owner decisions with date, alternatives, rationale, affected IDs and migration notes. Only accepted entries belong in a future learner dictionary. Retire superseded IDs and link replacements to them.

Classify new entries with `family` set to core, compound or unresolved. Link each compound to component IDs and use it in a glossed example. Rebuild the indexes, glyph samples and offline site with `python3 tools/reference.py && python3 tools/script.py && python3 tools/site_data.py`. Check with `python3 tools/check.py` and `node tests/keyboard.cjs`. For browser tests use the built-in browser tools or request permission for an outside-sandbox run of `python3 tests/site.py --outside-sandbox`. Never start Chrome or Playwright inside Codex’s sandbox, including through delegated agents. Do not retry failed launches under the same restrictions. The CLI flag acknowledges the required environment and does not change permissions.

For the listening library use Python 3.12 with `espeakng-loader==0.2.4`, the LAME encoder and mpg123. Run `python3 tools/record.py` from the repository root before checking changed headwords. It rebuilds the phonetic MP3s and manifest while preserving the separately recorded `tea.mp3`. If the story changes, update that recording and check it against the text before regenerating. Rebuild the web data after editing any learning materials. Run `python3 tests/audio.py` to decode all recordings.

Edit `data/tutor.json` for direct exchanges, `data/practice.json` for question patterns and `data/slots.json` for their permitted substitutions. Run `node tests/tutor.cjs` after rebuilding the studio. For a vocabulary-only change, `python3 tools/record.py --incremental` reuses intact audio when the spelling is unchanged. Use a full rebuild for pronunciation changes.

For the anthology, place new lines and their analyses in `data/corpus.json`. Reference their IDs from `data/anthology.json`, with optional speaker labels and an instrumental stem name in `web/music`. Regenerate the reader, annotated edition and offline bundle. Keep the blind edition free of English interpretations. Document any alternate compound splits in G34.

Run `python3 tests/editorial.py` to check dictionary spellings, sound boundaries, synonym links, clause order and compound usage before a checkpoint. Publication instructions are in [the release guide](docs/releasing.md). A private release includes reviewed and accepted records only. Leave later additions proposed until separately approved.

Public-life passages use original corpus IDs. Keep the four topics and three formats in `data/public-life.json` aligned with [the exercises](docs/public-life.md). When a line changes, rebuild the prompt packet, studio and sentence audio. Ask a reader to answer from the Elarin before showing choices or translations. The v1.0 learner tag is frozen. To reproduce it, check out its [M16 authoring revision](https://github.com/idevtm/elarin/tree/46bf539d36da2f4d2009f3f2a6233ebef2545c2b) in a separate directory.

Run `node tests/public.cjs` to verify question keys and the model audio references. Public-life examples after M16 belong to the development edition. The release tag stays unchanged.

Workshop prompts reference original analyzed corpus lines. Keep blind passages free of the question options and the answer rationale. Regenerate the indexes, script, site and audio after changes. Run `node tests/workshop.cjs` to check lookup, review filtering and exercise audio. Run the browser test only with the outside-sandbox permission described above.

For development checkpoints use `python3 tests/editorial.py`, `python3 tests/audio.py`, `node tests/keyboard.cjs`, `node tests/tutor.cjs`, `node tests/public.cjs` and `node tests/workshop.cjs`. The stage-specific audit `python3 tests/checkpoint.py 18` takes the checkpoint number and requires the private v1.0.0 tag in the checkout. It compares all accepted records against the release. Change that baseline only after an owner decision.

Use `data/sense-notes.json` for curated distinctions between near-synonyms and words that share an English gloss. `python3 tests/concordance.py` compares the family and meaning reports with actual dictionary and example links. Record ambiguous boundaries and examples in the working edition. Identical glosses are review cues, not automatic synonyms.
