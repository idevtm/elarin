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

## M9 · Elarin Orbit

The [four-page proof and practice book](practice.pdf) compares Facet, Current and Orbit with the same words at reading size and simulated quick pen speed. Facet keeps angular corners. Current slants rounded contours. Orbit keeps vertical stems and adds a small diamond at the start of letters. The diamond is optional in handwriting. Print the remaining pages at actual size. Test real handwriting with the protocol above.

Choose **one** desktop build, [TrueType](fonts/ElarinOrbit.ttf) or [OpenType CFF](fonts/ElarinOrbit.otf). They share a family name. Open it in your system font manager and select Elarin Orbit when displaying Latin or native text. The [web build](fonts/ElarinOrbit.woff2) loads automatically in the [desktop and mobile keyboard](keyboard.html). This is a touch and physical keyboard page, not an installed input method. Use Shift once per capital. Mobile number keys wrap onto two rows.

Latin capitals use a compact leading mark. Native text uses the full A16 mark before the lowercase glyph. There are no discretionary ligatures. A01–A35 use private code points U+E001 through U+E023 by numeric ID, except space and LF which stay ordinary whitespace. Transfer native text with the font. Without it, private characters can appear as boxes or unrelated signs. Use Latin for interchange. Only precomposed é is supported.

From the repository root, pipe UTF-8 text through `python3 tools/native.py` or back through `python3 tools/native.py --reverse`. Line endings normalize to LF. Rebuild fonts and worksheets with `python3 tools/typeface.py` in a Python environment containing FontTools, Brotli, Shapely and ReportLab. Run `node tests/keyboard.cjs` to cross-check the browser conversion against every stored corpus example.
