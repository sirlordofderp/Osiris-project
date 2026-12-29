"""Run python evidence.py CACHE [--download] [--write]. Requires openpyxl."""
import csv
import hashlib
import io
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import openpyxl

if not __debug__:
    raise SystemExit("Assertions required")
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(exist_ok=True, parents=True)
for name, meta in json.loads((root/"sources.json").read_bytes()).items():
    path = cache/name
    if not path.exists() and "--download" in sys.argv:
        with urllib.request.urlopen(meta["url"], timeout=60) as response:
            content = response.read()
        assert hashlib.sha256(content).hexdigest() == meta["sha256"]
        path.write_bytes(content)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == meta["sha256"]

# FP-054. Inspect concentration coverage, never convert to a recovered stock.
article = ET.parse(cache/"ren")
table = article.find(".//table-wrap")
rows = table.findall(".//tbody/tr")
assert len(rows) == 18 and "dry weight" in "".join(article.getroot().itertext())
for i, row in enumerate(rows):
    cells = ["".join(c.itertext()).strip() for c in row]
    assert cells[-4] == ("Culm", "Root", "Tuber")[i%3]
    assert all("±" in c for c in cells[-3:])
    if i%3 == 0:
        assert len(cells) == 5
with (root.parent/"feedstock/pot-links.csv").open() as f:
    links = list(csv.DictReader(f))
assert len(links) == 30 and sum(r["status"] == "matched" for r in links) == 20

# FP-057. Apply FP-017's unknown-reserve branch to observed dry harvest.
book = openpyxl.load_workbook(io.BytesIO((cache/"wam").read_bytes()),read_only=True)
header, *pots = book["Data"].values
assert header[6:9] == ("nFlowers","nAlive","totalBiomass")
assert len(pots) == len({p[:2] for p in pots}) == 840
assert "0.5 mg" in "".join(ET.parse(cache/"wamxml").getroot().itertext())
buf = io.StringIO()
out = csv.writer(buf,lineterminator="\n")
out.writerow("soil species pots alive_pots flowering_pots alive_flowering_pots missing_G proxy_candidate_G conditional_G1 established_G1 unidentifiable_G1".split())
for soil in ("Earth","Mars","Moon"):
    groups = []
    for species in sorted({p[2] for p in pots}):
        group = [p for p in pots if p[2:4] == (species,soil)]
        assert len(group) == 20
        # A numeric match to a proxy is ambiguous. Exclude conservatively.
        counts = [len(group)] + [sum(test(p) for p in group) for test in (
            lambda p:p[7]>0, lambda p:p[6]>0, lambda p:p[7]>0 and p[6]>0,
            lambda p:p[8] is None, lambda p:p[8] in (0.1,0.5),
            lambda p:p[7]>0 and p[8] is not None and p[8]>0 and p[8] not in (0.1,0.5))]
        # No initial reserve cap in S2. FP-017 lower bound is zero for every known G.
        counts.extend([0,len(group)-counts[-1]])
        groups.append(counts)
        out.writerow([soil,species,*counts])
    totals = list(map(sum,zip(*groups)))
    print(soil,totals)
    out.writerow([soil,"ALL",*totals])
path = root/"establishment.csv"
if "--write" in sys.argv:
    path.write_bytes(buf.getvalue().encode())
assert path.read_text() == buf.getvalue()
print("PASS: 54 organ concentration cells, 30 harvest keys, 840 distinct pots")
