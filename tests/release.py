"""Audit an actual learner ZIP, including its offline payload and internal links."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import posixpath
import re
import sys
import zipfile


def audit(path):
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert path.with_suffix(".zip.sha256").read_text().split()[0]==digest
    with zipfile.ZipFile(path) as archive:
        root=path.stem+"/"
        assert len(archive.namelist())==len(set(archive.namelist()))
        assert all(n.startswith(root) and posixpath.normpath(n)==n for n in archive.namelist())
        names={n[len(root):] for n in archive.namelist()}
        def get(name):
            return archive.read(root+name)
        def rows(name):
            return json.loads(get("data/"+name+".json"))
        sums={line[66:]:line[:64] for line in get("SHA256SUMS").decode().splitlines()}
        assert names==sums.keys()|{"SHA256SUMS"}
        for name,value in sums.items():
            body=get(name)
            assert hashlib.sha256(body).hexdigest()==value,name
            if name.endswith((".json",".js",".md",".html")):
                assert not re.search(rb"\b(?:L022|U11|U16|U17|Soltala|Ke ti nara)\b",body,re.I),name
            if name.endswith(".md"):
                links=re.findall(r"\]\(([^)#]+)",body.decode())
                for link in links:
                    resolved=posixpath.normpath(posixpath.join(posixpath.dirname(name),link))
                    assert resolved in names,(name,resolved)
        words,examples,rules=map(rows,("lexicon","corpus","rules"))
        assert Counter(w["family"] for w in words)=={"core":5000,"compound":10000}
        assert len(rules)==36
        assert all(x["status"]=="accepted" for table in (words,examples,rules) for x in table)
        assert all('/.' not in name and not name.endswith(('.dat','.env','.pyc')) for name in names)
        assert "web/audio/L022.mp3" not in names
        client=json.loads(get("web/data.js").decode().removeprefix("const DATA=").strip().removesuffix(";"))
        for records,source in [(client['words'],words),(client['rules'],rules),(client['corpus'],examples)]:
            assert [r["id"] for r in records]==[r["id"] for r in source]
        audio=json.loads(get("web/audio.json"))
        for row in words:
            assert audio[row["id"]][0]==row["form"]
        for rid,(_,expected) in audio.items():
            assert sums["web/audio/"+rid+".mp3"]==expected
        assert all(name in names for name in ["Open Elarin.html","web/index.html","docs/migration.md",
               "script/keyboard.html","script/practice.pdf","script/fonts/ElarinOrbit.woff2"])
        print(f"Verified {len(names)} files, {len(words)} entries, {len(examples)} examples and {len(audio)} speech clips")


if __name__=="__main__":
    audit(Path(sys.argv[1]))
