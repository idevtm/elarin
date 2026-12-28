"""Decode every clip with mpg123 and reject silence or implausibly short recordings."""
import array
import subprocess
from pathlib import Path

clips = [p for d in ("audio", "music") for p in Path("web", d).glob("*.mp3")]
for path in clips:
    pcm = array.array("h",subprocess.check_output(["mpg123","-qs",str(path)]))
    if len(pcm)<2205 or max(map(abs,pcm))<200:
        raise ValueError(f"Check audio {path}")
print(f"Decoded {len(clips)} non-silent recordings")
