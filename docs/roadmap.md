# Elarin roadmap

The long-term goal is **10,000 core words plus 30,000–50,000 derived words and compounds**, for **40,000–60,000 distinct dictionary entries**. The intermediate counts below are proposed cumulative targets. Each stage also has a practical test.

At M8 the [working lexicon](../data/lexicon.json) contained 551 entries, including 10 proposed compounds. One analysis remained unresolved. The first vocabulary task is to classify the existing entries before counting progress toward the core.

## Current position

The [private v1.0 learner edition](https://github.com/idevtm/elarin/releases/tag/v1.0.0) is frozen at M16. M17–M20 are available on main for review. M19 reached 40,000 classified entries. M20 added 178 [specialist proposals](../generated/specialties.md) supported by individual translation needs, for 40,178 classified entries. Further expansion toward 60,000 depends on new evidence. The [coverage report](../generated/coverage.md) separates accepted, proposed and unresolved counts. Human completion of both extended M15 tasks remains open. See [the trial log](trials.md).

## M9–M16 · First release

| Milestone | Core | Derived and compound | What to deliver and test |
|---|---:|---:|---|
| M9 · Writing system | — | — | Compare three alphabet designs with handwriting samples. Build fonts and keyboard layouts and verify round trips. Audit existing word families. |
| M10 · Interactive dictionary | 750 | 100 | Add bilingual search, script conversion, lessons and progress tracking. Let readers follow a compound to its components. |
| M11 · Spoken Elarin | 1,000 | 250 | Build the pronunciation library. Test listening at slow and conversational speeds, especially for similar words. |
| M12 · Everyday fluency | 1,500 | 500 | Cover daily tasks and services. Document advanced clauses, comparison and word formation. Test new constructions through unseen translations. |
| M13 · Conversation tutor | 2,000 | 1,000 | Add guided and unscripted practice. Check that corrections cite a rule or dictionary entry and flag uncertain readings. |
| M14 · Literature and culture | 3,000 | 3,000 | Add stories, poems, songs and idioms. Have independent readers translate original passages back without seeing the intended meaning. |
| M15 · Human learning trials | 4,000 | 6,000 | Have learners use the course independently, plan a meeting and retell a story. Revise confusing forms and repeat the trials. |
| M16 · Elarin v1.0 | 5,000 | 10,000 | Release a reviewed dictionary, grammar, course, script tools and audio collection. Publish coverage gaps and migration notes. |

## M17–M20 · Broader vocabulary

| Milestone | Core | Derived and compound | What to deliver and test |
|---|---:|---:|---|
| M17 · Public life | 6,500 | 15,000 | Cover education, civic life, work and travel. Test instructions, notices and interviews. |
| M18 · Abstract and technical language | 8,000 | 22,000 | Cover science, technology, philosophy and argument. Ask readers to explain unfamiliar concepts using the glossary. |
| M19 · Full core | 10,000 | 30,000 | Reach the lower target of 40,000 entries. Audit synonyms, gaps and word families against unseen conversations, essays and technical texts. |
| M20 · Specialist expansion | 10,000 | Up to 50,000 | Grow toward 60,000 entries where translation and specialist review reveal demand. Recheck earlier lessons for changes in meaning. |

## Counting and review

- **Core** includes independently listed base words, roots and grammatical particles. Count each stable lexical ID once. Keep unknown analyses separate until reviewed.
- **Derived and compound** includes documented formations with a meaning, component IDs or a derivation rule, and an example in context. For instance, *sol* and *mir* contribute two core entries. *Solmir* contributes one compound. A formation that also serves as a base for another word still counts once.
- Exclude spelling variants, inflections, extra senses, retired IDs and automatically generated combinations without evidence of use. Keep the owner’s decision on individually listed verbs. A shared ending alone does not establish derivation.
- Report proposed and accepted counts separately. Only owner-approved entries count toward published totals. At every checkpoint, regenerate the indexes, run `python3 tools/check.py`, and record independent reader findings and fixes in the [trial log](trials.md).
