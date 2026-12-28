# Learner distribution

## Building version 1.0

Start from the [reviewed M16 source revision](https://github.com/idevtm/elarin/tree/46bf539d36da2f4d2009f3f2a6233ebef2545c2b) recorded in the release notes. The learner tag contains the distribution tree. Use the source revision to rebuild it. Run these commands from its root with Python 3.12, Node.js, mpg123 available.

```sh
python3 tools/check.py
python3 tests/editorial.py
node tests/keyboard.cjs
node tests/tutor.cjs
python3 tests/audio.py
python3 tools/release.py /private/tmp/elar-package
python3 tests/release.py /private/tmp/elar-package/Elarin-1.0.0.zip
```

Extract the archive into an empty directory. For both source and extracted copies use the built-in browser tools or first request permission to run Playwright outside the sandbox. Only in that outside environment, run `python3 tests/site.py --outside-sandbox` and then append the absolute path to the extracted web/index.html for the second check. Never launch a browser inside the sandbox or retry a blocked launch under the same restrictions. Check the manifest inside the archive and compare the exterior SHA-256 with the published release. The package uses fixed ZIP timestamps and sorted paths. Build again on the same toolchain to verify reproducibility.

The release script reads explicitly accepted records only. Use the original release source tree for rebuilds, since material outside the dictionary, including course text and dialogue data, can change in later revisions. Do not mark later proposals accepted without a new owner decision. Do not distribute raw research notes, unapproved language data, Sound continuation files or personal responses.
