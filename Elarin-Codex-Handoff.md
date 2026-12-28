# Elarin — language design and repository handoff

28 December 2026 · Founding sketch v0.0 · Working target v0.1

**Purpose.** Build a constructed language that people can learn, speak, write and extend. The repository should let a reader take a sentence apart, understand why it means what it does, and write a new sentence using the same rules.

**Starting point.** One creative exchange produced a name, a sound and visual direction, some vocabulary and three samples of use. No implementation, complete grammar, approved sound inventory or native script is assumed. The user wants to continue the design in Codex. The project is independent of any fictional world or application.

**How to use this document.** Put it in the repository root. Start with the prompt below. Sections 1–2 preserve the sketch. Section 3 audits it. Sections 4–9 propose a way forward. All proposed linguistic and engineering choices are revisable. The user's later decisions take precedence.

## Start here — first Codex session

```text
Read Elarin-Codex-Handoff.md completely, plus applicable project instructions.
Inspect the working tree and preserve existing work. Implement milestone M0
from section 8 in this repository. Do the work, including running the checks.

Preserve every original spelling and English rendering from section 2.
Separate original material, proposed analyses and accepted language rules.
Give each source item a stable ID. Link analyses to those IDs. Never invent
a word-by-word reading for a passage just because it has an English translation.

Use the existing project stack where practical. In an empty repository use
Markdown, UTF-8 JSON and a small standard-library validator. Make one command
run all checks. Keep dependencies minimal. Include a short contributor guide.

Then demonstrate the proposed grammar with the worked examples from section 5
in a clearly marked draft. Report files changed, checks run, unresolved issues
and the three decisions in section 9 with recommendations and examples.
Do not promote proposals to accepted rules, publish, or choose a license.
Stop after M0 and the draft demonstration. Leave the next task in the README.
```

## 1. Design brief from the original exchange

The starting question was how an invented language might look in Latin letters. **Elarin** was proposed as its name, from *ela* ‘thought’ and *rin* ‘language’. The intended reading is “language of thought”.

Aim for a melodic, compact language with a recognizable written rhythm. The initial aesthetic references were Finnish, Japanese, Latin and Tolkien’s Elvish languages. Treat these as broad impressions. Develop Elarin's vocabulary and grammar independently.

The initial sketch set these goals.

- A predictable reading for every letter or letter combination, with no silent letters.
- Penultimate stress, with the treatment of short words and vowel sequences still to be defined.
- No grammatical gender, irregular verbs or obligatory articles.
- Productive word formation from reusable roots.
- Latin spelling as a universal transliteration. A later native writing system should use simple geometric forms, few strokes and work both by hand and on screen.

A useful aesthetic test is to read *Selai*, *Vaelen*, *Elarin*, *Solmir* and *Vaelora silen arunai* aloud together. A useful grammatical test is whether a beginner can change “I love you” to “Do you love me?” without memorizing a new verb form.

## 2. Source archive

These are the original forms and supplied translations. IDs and table formatting are editorial additions. Capitalization in the vocabulary tables reflects the original presentation. Treat the poem and paragraph as paired texts. Their translations do not establish the meanings of individual words.

### 2.1 Everyday expressions

| ID | Elarin | English |
|---|---|---|
| E01 | Selai | Hello |
| E02 | Vaelen | Goodbye |
| E03 | Merai | Thank you |
| E04 | Ai | Yes |
| E05 | Ne | No |
| E06 | Mi | I |
| E07 | Ti | You |
| E08 | Vi | We |
| E09 | Mi lira ti | I love you |
| E10 | Ke ti vara? | How are you? |
| E11 | Ke ti nara? | What is your name? |
| E12 | Mi ne sena | I don't understand |
| E13 | Ka vi tala? | Where are we going? |
| E14 | Aera es venai | The sky is beautiful |
| E15 | Mi vela sena mora | I want to know more |

### 2.2 Roots

| ID | Form | Meaning |
|---|---|---|
| R01 | Sol | Star |
| R02 | Lun | Moon |
| R03 | Ter | Earth |
| R04 | Aer | Sky |
| R05 | Mir | Light |
| R06 | Nor | Darkness |
| R07 | Sen | Knowledge |
| R08 | Vir | Life |
| R09 | Vel | Time |
| R10 | Tal | Movement |
| R11 | Rin | Language |
| R12 | Ela | Thought |

### 2.3 Constructed words

| ID | Form | Supplied meaning |
|---|---|---|
| C01 | Solmir | Starlight |
| C02 | Aertal | Flight |
| C03 | Velsen | History |
| C04 | Virsen | Biology |
| C05 | Solsen | Astronomy |
| C06 | Elatal | Reasoning |
| C07 | Elarin | Language of thought |
| C08 | Velmir | A memory, literally *light of the past* |
| C09 | Norvir | Life in darkness |
| C10 | Soltala | Interstellar travel |

### 2.4 Poem P01

Number the eight nonblank lines P01.1–P01.8 in order. Preserve the stanza break.

```text
Vaelora silen arunai.
En thira, en saura, en velai.
Noren althéa miran eshal,
talorien ven asa lunara.

Aelin mora, kaelin sera.
Ivara na solem, ivara na teren.
Elunai, elunai,
sa vira eternai.
```

```text
The universe breathes in silence.
In darkness, in light, in time.
Countless stars illuminate the void,
carrying the memory of creation.

Everything changes, everything remains.
We belong to the stars, we belong to the earth.
Together, together,
beyond eternity.
```

### 2.5 Prose T01

Keep the four sentences together in the archive. Use T01.1–T01.4 for later sentence-level commentary.

```text
En aruna, mi sera alen tera. Aera vira silen, lunara miran elen, e solai thira ven noran. Mi sena ne ke vira asa, ma mi sena ke vi tala. Vi es elari, vi es mirai, vi es sauren en vaelora.
```

```text
In the morning, I stand upon the earth. The sky breathes quietly, the moon shines gently, and stars disappear into darkness. I do not know why life exists, but I know that we move forward. We are thinkers, we are lights, we are sparks in the universe.
```

## 3. What needs resolving

The sketch was written for sound and appearance. It has no single demonstrated grammar. Preserve the original creative material even if a future teaching edition changes substantially.

| Evidence | Open problem | Recommended treatment |
|---|---|---|
| *Selai, Ai, Vaelen, Aera, althéa* | Vowel grouping changes the stress position. The acute accent is unexplained. | Compare readings aloud before fixing pronunciation. Keep the accent in the archive. |
| *thira, eshal* | Are *th* and *sh* single sounds? | Decide what happens when two roots meet at the same spelling. |
| *aer / aera, ter / tera, lun / lunara* | No noun endings have been established. | Record the longer forms independently until a productive pattern explains them. |
| *vel / vela*, *vir / vira* | Adding *-a* to “time” would unexpectedly yield “want” under a universal verb rule. | List *vela* separately. Require supporting examples for derivations. |
| *mora* in E15 and P01.5 | “More” and “changes” are both plausible readings from context. | Document uncertainty. Avoid unnecessary homonyms in beginner material. |
| *Mi ne sena* and *Mi sena ne ke …* | Negation appears in different positions. | Prefer preverbal *ne* in ordinary speech. Investigate the prose separately. |
| *Ke ti vara?*, *Ke ti nara?*, *Ka vi tala?* | *Ke* could be a question marker or a content word. Possession is unclear. | Store the first two as expressions until substitutions work. |
| *solai, solem, teren, mirai, venai* | Similar endings might indicate number, case or derivation. | No general plural or case rule can be inferred yet. |
| *Velmir* | *vel* means time. “Past” is narrower. | Keep “light of the past” as source imagery. Gloss the parts as time + light. |
| *Soltala* | The supplied noun ends like the possible verb *tala*. | Compare *soltal* as an activity and *soltala* as a verb before adopting either. |
| *silen, miran, lunara, thira* across both literary texts | Corresponding English phrases do not align reliably. | Annotate at passage level first. Allow unresolved spans. |

Avoid explaining every mismatch as poetic license. A deliberate poetic construction needs a documented ordinary equivalent and an explanation of the effect.

## 4. Pronunciation experiment A

This is a testable draft. Keep a second reading available for comparison. Slashes enclose phonemes, periods separate syllables and ˈ marks the stressed syllable.

- Use five vowel qualities *a e i o u* /a e i o u/. Try *ai* /ai̯/ as one nucleus and *ae* /a.e/ as two. Other vowel sequences default to separate nuclei.
- Start with the consonants found in the sketch. Try *k* /k/, *l* /l/, *m* /m/, *n* /n/, *r* /ɾ/, *s* /s/, *t* /t/, *v* /v/, *sh* /ʃ/ and *th* /θ/. The independent value of *h* is open.
- In simple words, let a single intervocalic consonant begin the next syllable. Start with one consonant per onset and permit a single final consonant per syllable. Record exceptions and compound boundaries explicitly.
- Stress the penultimate syllable of the whole word. A single syllable takes the stress in isolation. Leave phrase-level stress for a later pass.
- Preserve punctuation and case for display. Use Unicode NFC and case folding for lookup. Keep accents significant unless a later decision establishes an equivalent spelling.

| Form | Reading A | What it tests |
|---|---|---|
| Ai | /ai̯/ | One syllable |
| Selai | /ˈse.lai̯/ | Final diphthong |
| Vaelen | /va.ˈe.len/ | Adjacent vowels |
| Aera | /a.ˈe.ɾa/ | Word-initial hiatus |
| Elarin | /e.ˈla.ɾin/ | Name and stress |
| Solmir | /ˈsol.miɾ/ | Compound boundary |
| Vaelora | /va.e.ˈlo.ɾa/ | Four syllables |

**Reading B** changes only *ae* to /ae̯/. Compare *Vaelen* /ˈvae̯.len/ and *Aera* /ˈae̯.ɾa/ against A. Record which reading sounds more natural and whether a second reader can reproduce it from the rules. Separately test *th* /θ/ against /t/ with a revised spelling if needed.

A spelling rule must work on a word the reader has never seen. If a compound produces an accidental digraph or diphthong, test a visible boundary such as a hyphen. Avoid requiring dictionary knowledge to pronounce it.

## 5. Minimal grammar experiment

Prefer the smallest set of rules that produces useful new utterances. Each rule below is a proposal. Examples with a D prefix are new test material.

| ID | Draft rule | Evidence or motivation |
|---|---|---|
| G01 | Use subject–verb–object order. Use the same pronoun form in either role. | E09 gives one direction. D01 tests the reverse. |
| G02 | Keep the verb unchanged across persons. Leave present time unmarked. | Fits the design goal of regular verbs. |
| G03 | Place *ne* immediately before the predicate it negates. | E12 supports this. T01.3 requires review. |
| G04 | Use *es* between subject and descriptive predicate. | E14 |
| G05 | Put *ka* first for a location or destination question. | E13 directly supports destination only. |
| G06 | Trial *li* at the start of yes/no questions. | New particle to keep yes/no questions distinct from E10–E11. |
| G07 | Let *vela* take a following verb with the same understood subject. | A possible analysis of E15. |
| G08 | In compounds the final root names the category. Earlier roots narrow it. | C01, C03–C05 and C07. The semantic relationship varies. |

### Worked teaching examples

The gloss line gives the role or sense of each word. It stays separate from idiomatic English. 1SG, 2SG and 1PL mean first person singular, second person singular and first person plural. NEG marks negation, Q a yes/no question and COP the linking verb. Singular *ti* is a working assumption.

```text
E09    Mi    lira   ti
       1SG   love   2SG
       I love you.

D01    Ti    lira   mi.
       2SG   love   1SG
       You love me.

D02    Li   ti    lira   mi?
       Q    2SG   love   1SG
       Do you love me?

D03    Vi    ne    tala.
       1PL   NEG   go
       We are not going.

D04    Aera   ne    es    venai.
       sky    NEG   COP   beautiful
       The sky is not beautiful.

D05    Mi    vela   tala.
       1SG   want   go
       I want to go.
```

Test the scope of *ne* with *Mi ne vela tala* (“I don't want to go”) and *Mi vela ne tala* (“I want to stay put”, more literally “I want not to go”). If speakers cannot recover the difference, revise the complement rule.

### Word formation

Start with *sol + mir → solmir* and *vir + sen → virsen*. Contrast the general component gloss “life + knowledge” with the conventional sense “biology”. Draft *lunsen* could refer to the study of the Moon. Ask whether a reader can infer that without a dictionary. Record multiple plausible interpretations.

Treat *sen → sena* and *tal → tala* as candidate pairs. Test *-a* on several new roots before generalizing it. Decide how vowel-final roots such as *ela* behave. Keep word class, morphological analysis and English sense separate.

### Missing grammar in recommended order

1. Pronouns for third person and plural addressees. Decide whether *vi* includes the listener by default.
2. Noun phrases, property words, demonstratives, quantity, optional plurality and possession. Distinguish “my name” from “I am called”.
3. Content questions, yes/no questions, requests, commands and short answers.
4. Location, direction, source and time. Distinguish “at home”, “going home” and “from home”.
5. Past, future, completion, ongoing action, ability, obligation and desire. Try independent particles before adding paradigms.
6. Coordination, relative clauses, reported speech and reasons. Revisit T01.3 when embedded questions work.
7. Counting, dates, comparisons, names, loanwords, register, idioms and verse.

For each topic give a rule, two contrasting examples, a new example using familiar words and one boundary case. State when context supplies information that English requires explicitly.

## 6. Repository design

Keep the first version readable in a plain Git viewer. Use the paths below as defaults for a new repository. Adapt them to existing conventions.

| Path | Responsibility |
|---|---|
| `README.md` | Purpose, current status, sample, check command and next task |
| `AGENTS.md` | Short editing instructions for future Codex sessions, integrated with existing guidance |
| `Elarin-Codex-Handoff.md` | Historical brief and original proposals |
| `archive/sketch.md` | Verbatim copy of section 2, including IDs and translations |
| `docs/phonology.md` | Spelling, IPA, syllabification, stress and alternatives |
| `docs/grammar.md` | Numbered rules and worked examples |
| `docs/decisions.md` | Dated decisions, rationale, alternatives and affected IDs |
| `docs/open-questions.md` | Current issues with contrasting examples |
| `data/lexicon.json` | Root, word, particle and expression entries |
| `data/corpus.json` | Source and new utterances, with references and optional analyses |
| `data/rules.json` | Rule IDs, status and links to the descriptive sections |
| `tools/` and `tests/` | Validation, fixtures and later dictionary generation |
| `generated/` | Reproducible reference material once generation is useful |
| `script/` | Later glyph specifications, mapping and rendering samples |

The archive is authoritative for historical wording. Data files govern dictionary entries and examples. Grammar prose governs the content of rules. The decision log records why they changed. Avoid maintaining the same editable dictionary in JSON and Markdown.

### Data contract

Use UTF-8 JSON arrays of records. Prefer stable identifiers unrelated to spelling so a spelling change preserves links. Store source IDs separately from record IDs. Keep original text unmodified and normalize only derived search keys.

- **Origin** records where a form came from, such as `sketch` or `new`.
- **Status** records editorial confidence in a specific analysis or rule. Use `unresolved`, `proposed`, `accepted` or `retired`. An original spelling can have a proposed analysis.
- **Lexicon** records need an ID, form, kind, sense list, origin, source references and status. Add pronunciation, parts, word class, usage and examples when known. Distinguish unknown analysis from a known indivisible word.
- **Corpus** records need an ID, text, English rendering, origin, source references and status. Annotations can include token references, glosses, rule IDs and editorial notes. Retain stanza boundaries. Allow partial annotations for the archive.
- **Rules** need an ID, status, descriptive reference and examples. Keep rejected alternatives in the decision log.
- **Revisions** link a new version to the old record. Retire obsolete IDs without reusing them. Never silently replace a historical translation.

Illustrative lexicon records follow. The first two supply the component IDs for the third.

```json
[
  {"id":"L001","form":"sol","kind":"root","senses":["star"],"origin":"sketch","sources":["R01"],"status":"proposed"},
  {"id":"L005","form":"mir","kind":"root","senses":["light"],"origin":"sketch","sources":["R05"],"status":"proposed"},
  {"id":"L013","form":"solmir","kind":"compound","senses":["starlight"],"parts":["L001","L005"],"origin":"sketch","sources":["C01"],"status":"proposed"}
]
```

A new corpus record can link back to its inspiration without claiming that the original contained this sentence.

```json
[
  {"id":"D01","text":"Ti lira mi.","english":"You love me.","origin":"new","sources":["E09"],"status":"proposed","gloss":["2SG","love","1SG"],"rules":["G01","G02"]}
]
```

### Editing workflow

1. Start from a meaning someone needs to express. Search existing words, senses and compounds first.
2. Add a proposal with its motivation and at least one example. For a grammar change include a sentence that distinguishes it from the previous rule.
3. Identify effects on existing examples, pronunciation and generated pages. Run the checks.
4. Record the owner's decision before treating a proposal as accepted. Include date, question, chosen solution, reasons, affected IDs and migration notes.
5. Update teaching material and regenerate derived files together. Keep the archival wording intact.

## 7. Verification

Use one documented local command. In an empty project a reasonable default is `python3 tools/check.py` using the standard library. Run the same command in CI when CI is introduced. Print the file, record ID and reason for each failure. Exit nonzero on errors.

| Check | Expected behavior |
|---|---|
| Source fidelity | Compare the archive to section 2. Verify all IDs, punctuation, accents, line order and paragraph breaks. |
| Structure | Reject malformed JSON, duplicate IDs, missing required fields, invalid statuses and dangling references. |
| Compounds | Detect direct and indirect cycles. Validate listed components. Require a documented spelling rule when accepted forms differ from simple joining. |
| Lookup | Warn on matching normalized spellings. Allow explicit homonyms with distinct senses. Preserve *althéa* through a round trip. |
| Corpus | For fully annotated examples, check token and gloss alignment using a documented punctuation convention. Allow unresolved archival items and report their count. |
| Acceptance | Flag an accepted teaching example that relies on an unresolved rule or unidentified word. Keep draft material out of the accepted dictionary by default. |
| Pronunciation | Once an inventory is selected, test vowel sequences, word boundaries, digraphs, stress and invalid spellings. |
| Generated output | Once a generator exists, verify deterministic sorting, stable links and identical output on consecutive runs. |

Keep a failing fixture for a missing component, a two-entry cycle and a duplicated ID. Check that the validator rejects each for the intended reason. A green check establishes internal consistency. Human review still determines naturalness and meaning.

## 8. Milestones and completion criteria

### M0 — Preserve and inspect

- [ ] Create the archive and confirm 15 everyday pairs, 12 roots, 10 constructed words, one eight-line poem and one four-sentence paragraph.
- [ ] Import roots and constructed words into the lexicon. Keep uncertain analyses open, especially C10. Store all everyday pairs and both literary texts in the corpus.
- [ ] Add the issue register, pronunciation comparison, draft G01–G08 and D01–D05. Keep source and draft examples visibly distinct.
- [ ] Implement source fidelity, structure and compound reference/cycle checks with positive and negative fixtures.
- [ ] Document one check command, run it and report actual counts. Leave a readable README and contribution instructions.

### M1 — Establish a speakable core

- [ ] Resolve the three decisions below. Document a complete reading for every accepted word, including the language name.
- [ ] Produce a one-page pronunciation guide, a short basic grammar and a two-person dialogue with a greeting, question, answer, misunderstanding and correction.
- [ ] Give every everyday item a reviewed reading or an explicit unresolved issue. Provide a revised teaching version where needed.

### M2 — Test independent use

- [ ] Build toward roughly 100 useful headwords and 40 analyzed sentences. These are planning estimates. Prioritize coverage of actual conversations.
- [ ] Cover self-introduction, family, food, navigation, time, everyday tasks and the night sky. Include ordinary speech alongside literary language.
- [ ] Generate Elarin–English and English–Elarin indexes. Keep multiple senses visible.
- [ ] Ask a reader to translate five unseen sentences in both directions using only the guide. Record ambiguities and revise the rules.

Suggested unseen meanings include “Do you understand me?”, “We want to go home”, “Where is the moon?”, “I saw two stars yesterday” and “My name is …”. Reserve these until the relevant vocabulary exists.

### M3 — Return to the literature

- [ ] Prepare a parallel edition with the archival text, a regularized Elarin version, literal glosses and an idiomatic English translation.
- [ ] Explain material changes line by line. Mark the places where preserving cadence costs literal fidelity.
- [ ] Write an original short passage using the established grammar and have it translated back without showing the English intention.

### M4 — Native writing system

- [ ] Compare an alphabet with a syllable-based design using the same words and handwriting samples. Start with an alphabet if compactness and reversible transcription dominate.
- [ ] Define direction, baseline, joining, punctuation, word boundaries, numerals and handling of names. Test at small sizes and with hurried handwriting.
- [ ] Give each glyph a stable ID and vector drawing. Store example strings as glyph IDs while the design evolves.
- [ ] Test Latin → glyph sequence → Latin on all accepted examples. Specify treatment of capitalization and punctuation before claiming lossless conversion.
- [ ] Defer fonts, keyboards and encoding choices until the shapes and mapping are stable.

## 9. First three owner decisions

| Decision | Recommended starting point | Consequence |
|---|---|---|
| How should *ae* sound? | Try reading A first, then B aloud. Keep *ai* as one syllable in both. | Changes the rhythm of *Aera* and *Vaelen* and determines stress tests. |
| How much of the original prose should constrain the grammar? | Preserve every source form. Let the everyday phrases guide ordinary grammar and edit the literary teaching edition separately. | Allows regular negation without losing the original poem or prose. |
| How productive should endings be? | Start with invariant verbs and explicit vocabulary entries. Test *-a* on a small set before making it productive. | Avoids accidentally deriving “want” from “time” and keeps C10 open. |

**First release test.** A learner should be able to pronounce the name, read a short dialogue, find every word in the dictionary and write a new question that another reader can answer. That is the point at which expanding the vocabulary becomes worthwhile.
