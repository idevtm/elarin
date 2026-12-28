# Elarin

Elarin is a constructed language built around reusable roots and predictable speech.
Its proposed name joins *ela* (thought) and *rin* (language).

[First words · no typing](web/index.html#start) · [Eight lessons](docs/course.md) · [Conversation practice](generated/dialogue.md) · [Dictionary](generated/elarin.md)

[Download Elarin 1.0](https://github.com/idevtm/elarin/releases/tag/v1.0.0) · Private learner edition

The owner-approved edition includes **5,000 core words and 10,000 compounds**, 10,249 analyzed corpus records and 36 grammar rules. The development checkout adds 5,000 proposed core words and 20,178 proposed compounds. It also preserves one unresolved word and three unresolved archival records.

[Open the local studio](web/index.html) · [Public life](web/index.html#public) · [Workshop](web/index.html#workshop) · [Practice conversation](web/index.html#tutor) · [Read Three cups](web/index.html#reader)

**M1 · Speakable core.** Start with [the pronunciation guide and dialogue](docs/start.md). See the [three owner decisions](docs/decisions.md). The owner approved the reviewed M16 edition. Later additions require a separate decision.

| Evidence | Elarin | English |
|---|---|---|
| E09 · source | Mi lira ti | I love you |
| D01 · draft | Ti lira mi. | You love me. |
| D02 · draft | Li ti lira mi? | Do you love me? |

Try swapping the pronouns while keeping *lira* unchanged. Then add *li* to ask a yes/no question. The [grammar](docs/grammar.md) explains these rules and glosses.

## Explore the sketch

- The [archive](archive/sketch.md) preserves the 15 everyday expressions, 12 roots, 10 constructed words, poem and prose from the [handoff](Elarin-Codex-Handoff.md).
- The [lexicon](data/lexicon.json), [corpus](data/corpus.json) and [rule index](data/rules.json) link analyses to that evidence.
- The [open questions](docs/open-questions.md) explain why *Soltala* remains unanalyzed and why the literary translations apply to whole passages.

## Explore the working edition

**M2 · Independent use.** Browse [Elarin → English](generated/elarin.md), [English → Elarin](generated/english.md) and [analyzed examples](generated/examples.md). Try the [reader trial](docs/test.md). Regenerate review pages with `python3 tools/reference.py`.

**M3 · Literature.** Read the [parallel edition and line notes](docs/parallel.md) or translate the [new passage](docs/blind.md) without a supplied English text.

**M4 · Writing.** Compare the [alphabet and syllable trial](script/README.md). Rebuild samples with `python3 tools/script.py`.

![Elarin writing samples](script/plate.svg)

## Check the data

Run `python3 tools/check.py` from this directory. Only the Python 3 standard library is needed.
The checks compare the archive with the handoff, validate links and glosses, inspect compounds and run positive and negative fixtures. Human review determines meaning and naturalness.
See [contributing](CONTRIBUTING.md) for editing conventions.

## Building the working language

**M5 · Grammar.** See [rules G01–G24](docs/grammar.md), the [source review](docs/open-questions.md) and [independent stress tests](docs/trials.md).

**M6 · Vocabulary.** Browse [working entries by topic](generated/topics.md). The working set includes roots and particles. See each entry for its review status.

**M7 · Everyday conversation.** Rehearse [five short dialogues](generated/dialogue.md), change a detail, and check the linked analyses. G25–G28 cover calendar dates, 24-hour times, prices, feelings, choices and requests.

**M8 · Independent study.** Work through the [eight lessons](docs/course.md), [transfer test](docs/transfer.md) and blind passage before opening the [key](docs/answers.md). At M8 the working edition contained 551 entries, 132 corpus records and 28 rules.

## Roadmap

The [M9–M20 roadmap](docs/roadmap.md) targets **10,000 core words** and **30,000–50,000 additional derived words and compounds**. The working edition includes 10,000 core words and 30,178 documented compounds. Further specialist additions require translation evidence and review.

**M9 · Elarin Orbit.** Download [fonts and tracing sheets](script/README.md#m9--elarin-orbit) or open `script/keyboard.html` locally. The [family audit](docs/trials.md#m9--families-and-writing) distinguishes proposals from accepted vocabulary.

**M10 · Language studio.** Open [web/index.html](web/index.html) from a local checkout. For stable browser storage run `python3 -m http.server 8765 --bind 127.0.0.1` at the repository root and visit [the local studio](http://127.0.0.1:8765/web/). All pages use local assets. Review schedules, quiz best score and self-marked lesson progress stay in browser storage. Clearing site data removes them. No accounts or external services are used.

**M11 · Spoken Elarin.** Open [the listening room](web/index.html#listening) locally for a conversational recording, separated words, ten contrast drills and five role-play dialogues. At M11, all 1,251 entries had modeled audio and IPA. See [voice sources and limitations](docs/listening.md) and [test results](docs/trials.md#m11--listening).

**M12 · Everyday fluency.** Practice [repairs, bookings and refunds](generated/dialogue.md) and try [comparison, relative clauses and time clauses](docs/grammar.md#G29). See the [blind trials](docs/trials.md#m12--everyday-fluency).

**M13 · Conversation tutor.** Open [Tutor](web/index.html#tutor) for eleven role-play scenes and free text with local, rule-based feedback. Read the [guide and limits](docs/tutor.md).

**M14 · Literature and culture.** Open [the reading room](web/index.html#reader) locally to explore two stories, two poems, two songs with instrumental tracks and three idioms. Switch on English or Orbit and select a word for pronunciation. For a text-only challenge start with [the blind reader](generated/reader.md) before consulting [the parallel edition](generated/anthology.md).

**M15 · Learning trials.** Start with [six short choices](web/index.html#start). After the course try [the two-round trial](web/index.html#trial). See the [protocol](docs/human-trials.md), [results](docs/trials.md) and [coverage report](generated/coverage.md).

**M16 · Private v1.0.** Unpack the [learner ZIP](https://github.com/idevtm/elarin/releases/download/v1.0.0/Elarin-1.0.0.zip) and open **Open Elarin.html**. See [migration and coverage gaps](docs/migration.md), [owner decisions](docs/decisions.md) and [build notes](docs/releasing.md).

**M17 · Public life.** Practice [twelve situations](web/index.html#public) in education, public services, work and travel. Listen at either speed, answer by choosing a meaning and try a short reply. No microphone or typing is required. See the [printable packet](generated/public-life.md), [key](generated/public-key.md) and [facilitator notes](docs/public-life.md).

**M18 · Abstract and technical language.** Open [Workshop](web/index.html#workshop) to explain a concept in ordinary language. Tap unfamiliar words and compare interpretations. For a blind reading, use the [prompt packet](generated/explain.md) before the [models](generated/explain-key.md).

**M19 · Words in context.** Try the [conversation, essay and technical readings](generated/transfer.md). Compare [English senses](generated/meanings.md) and see [entries awaiting context](generated/gaps.md). The dictionary can filter by approval, shared senses, example use and family membership.

**M20 · Specialist expansion.** Try [twelve field cases](generated/specialist.md) before reading the [models](generated/specialist-key.md). The [register](generated/specialties.md) links 178 proposals to specific translation needs across six fields.

## Review status

The working dictionary has **40,179 entries** including one unresolved item. The 30,661 corpus records include both teaching and archival material. Of 44 numbered grammar rules, 36 are approved and eight proposed. The [review log](docs/trials.md) records remaining gaps. The private 1.0 download stays fixed at the M16 checkpoint.
