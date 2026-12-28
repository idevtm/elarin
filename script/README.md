# Elarin writing study

![Alphabet, syllable signs and simulated pen samples](plate.svg)

## Working alphabet

Read from left to right and stack lines downward. On a ten-unit square the normal top is 2 and the baseline is 8. Leave one unit between cells. Never join letters. Follow the point order in [the stroke register](glyphs.json), lifting the pen between polylines. Each row has an immutable ID. Retire a sign by retaining its ID.

- Spell one character per cell. Keep both letters of *ai*, *th* and *sh*. Preserve *é* with A15, even while its sound is open.
- A16 precedes exactly one uppercase letter. Write names by spelling, with a case mark for each capital. Preserve foreign names outside the script until an explicit spelling is agreed.
- A17 leaves a blank cell per space. A18 moves to the start of the next line. Neither deposits ink. A19–A25 represent question mark, exclamation mark, period, comma, hyphen, colon and straight apostrophe. Keep punctuation in its own cell without inserting spaces.
- A26–A35 represent decimal digits 0–9 in reading order. Preserve leading zeros. A decimal point uses A21.
- Conversion concerns [ID sequences](examples.json). The input alphabet uses precomposed letters and LF line breaks. Unsupported characters fail. A drawing alone cannot recover trailing spaces or distinguish all layout decisions.

Try `python3 tools/script.py "Elarin"` from the root. The result is `A16 A02 A07 A01 A10 A03 A09`. Run without arguments to rebuild the plate and samples.

## Compactness trial

Compare lowercase spellings to isolate the letter shapes. S01–S09 each encode a whole syllable. They cover only these four specimens. Count pen strokes by polylines, even when a line changes direction.

|Specimen|Alphabet cells|Syllable cells|Alphabet strokes|Syllable strokes|
|---|---:|---:|---:|---:|
|e la rin|6|3|6|5|
|se lai|5|2|5|4|
|va e len|6|3|6|6|
|sol mir|6|2|6|4|
|Total|23|10|23|19|

The syllable trial saves 13 cells but only four pen lifts across the words. Keep the alphabet as the prototype because its 15 letters already spell the entire archive and *ae* needs no parsing decision during transcription. Revisit syllable signs if writing space proves more important than learning a larger inventory.

## Pen and screen tests

The rust samples use deterministic slant and endpoint displacement up to 0.45 units. At 12 and 16 pixels per cell the checks sample each segment, round to the nearest pixel and compare the resulting centerlines. No two inked signs within either inventory had identical masks in either style. This does not measure recognition.

For the human trial, copy each row twice onto paper, first carefully and then in one quick pass. Cover the originals and transcribe the copies in shuffled order. Record elapsed time, dropped marks and mistaken pairs for each style. Pay particular attention to *e* versus *é* and the corner of *l* versus *i*. Handwritten samples and reader timings are pending. Keep fonts and keyboards deferred.
