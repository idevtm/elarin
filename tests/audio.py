"""Decode every clip with mpg123 and reject silence or implausibly short recordings."""
import array
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess


def check_clip(path):
    pcm = array.array("h", subprocess.check_output(["mpg123", "-qs", str(path)]))
    if len(pcm)<2205 or max(map(abs, pcm))<200:
        raise ValueError(f"Check audio {path}")


if __name__=="__main__":
    clips = [p for d in ("audio", "music") for p in Path("web", d).glob("*.mp3")]
    if not clips:
        raise ValueError("No audio files found")
    with ThreadPoolExecutor(max_workers=3) as pool:
        for _ in pool.map(check_clip, clips):
            pass
    print(f"Decoded {len(clips)} non-silent recordings")
