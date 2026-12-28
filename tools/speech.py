"""Reading A for the working vocabulary."""
import re


def ipa(form):
    syllables = []
    for part in form.lower().split("-"):
        units = re.findall("ai|sh|th|.", part)
        vowels = [i for i, u in enumerate(units) if u in ("a", "e", "i", "o", "u", "ai")]
        if not vowels or vowels[0] > 1 or len(units) - vowels[-1] > 2:
            raise ValueError(f"{form}: invalid word edge")
        start = 0
        for a, b in zip(vowels, vowels[1:]):
            if b - a > 3:
                raise ValueError(f"{form}: invalid cluster")
            end = max(a + 1, b - 1)
            syllables.append(units[start:end])
            start = end
        syllables.append(units[start:])
    sounds = dict(ai="ai̯", sh="ʃ", th="θ", r="ɾ")
    sounds.update({c: c for c in "aeiouklmnstv"})
    try:
        parts = ["".join(sounds[u] for u in group) for group in syllables]
    except KeyError as error:
        raise ValueError(f"{form}: unknown sound {error}") from error
    if len(parts) > 1:
        parts[-2] = "ˈ" + parts[-2]
    return "/" + ".".join(parts) + "/"
