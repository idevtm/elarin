# Elarin

Elarin is a constructed language built around reusable roots and predictable speech.
Its proposed name joins *ela* (thought) and *rin* (language).

**M0 · Founding sketch preserved.** All analyses are provisional. No rules or dictionary entries have been accepted.

| Evidence | Elarin | English |
|---|---|---|
| E09 · source | Mi lira ti | I love you |
| D01 · draft | Ti lira mi. | You love me. |
| D02 · draft | Li ti lira mi? | Do you love me? |

Try swapping the pronouns while keeping *lira* unchanged. Then add *li* to ask a yes/no question. The [grammar experiment](docs/grammar.md) explains the proposed rules and glosses.

## Explore the sketch

- The [archive](archive/sketch.md) preserves the 15 everyday expressions, 12 roots, 10 constructed words, poem and prose from the [handoff](Elarin-Codex-Handoff.md).
- The [lexicon](data/lexicon.json), [corpus](data/corpus.json) and [rule index](data/rules.json) link proposed analyses to that evidence.
- The [open questions](docs/open-questions.md) explain why *Soltala* remains unanalyzed and why the literary translations apply to whole passages.

## Check the data

Run `python3 tools/check.py` from this directory. Only the Python 3 standard library is needed.
The checks compare the archive with the handoff, validate links and glosses, inspect compounds and run positive and negative fixtures. Human review determines meaning and naturalness.
See [contributing](CONTRIBUTING.md) for editing conventions.

## Next task · M1

Read *Vaelen* and *Aera* aloud using [both readings](docs/phonology.md), then ask another reader to reproduce them. Record the owner's [three decisions](docs/decisions.md) before drafting the pronunciation guide and dialogue.
