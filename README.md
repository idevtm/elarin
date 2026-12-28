# Elarin 1.0 · Private learner edition

Extract the complete folder, then open **Open Elarin.html**. Start with one greeting. Nothing needs to be installed. Keep the web, audio and script directories together.

- [First words](web/index.html#start) offers six short listening choices.
- [Eight lessons](docs/course.md) lead to [the learning trial](docs/human-trials.md).
- [Elarin → English](generated/elarin.md) and [English → Elarin](generated/english.md) link the two indexes. Search in the [studio](web/index.html#dictionary) for faster access.
- [Grammar](docs/grammar.md), [phrases](generated/examples.md) and [conversation practice](generated/dialogue.md) explain the patterns.
- [Listening](docs/listening.md), [tutor](docs/tutor.md), [reading room](web/index.html#reader) and [Orbit](script/README.md) support individual practice.
- [Migration and limitations](docs/migration.md) and [coverage](generated/coverage.md) describe what the edition includes.

For consistent progress storage use a local server. Run `python3 -m http.server 8765 --bind 127.0.0.1` from this folder, then open http://127.0.0.1:8765/web/#start in a browser. Trial answers clear on navigation. Save a report before leaving.

The SHA256SUMS file lists file digests relative to this directory. Run `shasum -a 256 -c SHA256SUMS` here to check the extracted files.
