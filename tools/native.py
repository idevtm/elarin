"""Lossless Unicode private-use representation of the A-series."""
import sys
from script import ALPHA, encode, decode

TO_NATIVE = {gid: (ch if ch.isspace() else chr(0xe000 + int(gid[1:])))
             for ch, gid in ALPHA.items()}
FROM_NATIVE = {v: k for k, v in TO_NATIVE.items()}


def native(text):
    return "".join(TO_NATIVE[g] for g in encode(text))


def latin(text):
    try:
        return decode([FROM_NATIVE[c] for c in text])
    except KeyError as exc:
        raise ValueError(f"Unknown native character {exc}") from exc


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    try:
        sys.stdout.write((latin if args.reverse else native)(sys.stdin.read()))
    except ValueError as exc:
        parser.error(str(exc))
