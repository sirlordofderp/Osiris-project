"""Run with the Zenodo v2 CSV path. No missing-as-zero conversion."""
import csv, hashlib, io, sys
from pathlib import Path
if len(sys.argv)==1:
    print("Pass the v2 CSV filename for data verification.")
    sys.exit()
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=="a254ed8bd8dca4a5ffd10c3e06fb546b986cbaeb0c7f95afc716398ab3d3751c"
head,*rows=csv.reader(io.StringIO(b.decode()))
assert len(set(tuple(r[:2]) for r in rows))==len(rows)==80
assert all(r[9] and r[10] for r in rows)
assert sum(bool(r[2] and r[3]) for r in rows)==76
assert all(not r[6] and not r[7] for r in rows if r[0].startswith("LRS100"))
assert any(r[:2]==["LRS25+","6"] and r[7] and not r[6] for r in rows)
for g in sorted(set(r[0] for r in rows)):
    cells=[r for r in rows if r[0]==g]
    assert len(cells)==8
    print(g, "root+shoot, count+weight:", *(sum(bool(r[i] and r[j]) for r in cells) for i,j in ((2,3),(6,7))))
