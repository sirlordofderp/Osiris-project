"""Replay with python check.py CACHE [--download]. Standard library only."""
import csv
import hashlib
import json
import sys
import urllib.request
from decimal import Decimal as D
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
sources = json.loads((root/"sources.json").read_bytes())
for accession, item in sources.items():
    pdf = item["scope"] == "PDF"
    path = cache/(accession if pdf else accession+".json")
    if path.exists():
        raw = path.read_bytes()
    elif "--download" in sys.argv:
        with urllib.request.urlopen(item["url"],timeout=45) as f:
            raw = f.read()
    else:
        raise FileNotFoundError(path)
    payload = raw if pdf else json.loads(raw)["abstract"].encode()
    assert hashlib.sha256(payload).hexdigest() == item["sha256"], accession
    if not path.exists():
        path.write_bytes(raw)

with (root/"potato.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({r["element"] for r in rows}) == 11
assert sum(bool(r["fig1_potato_residue_pct"]) for r in rows) == 8
assert sum(bool(r["fig4_potato_demand_pct"]) for r in rows) == 10
masses = {r["element"]:D(r["table2_mg_L"])*5 for r in rows}
assert masses["K"] == 16260 and masses["Ca"] == D("184.5")
assert D("273.6")/D("30.4") == 9
print("PASS: nine NTRS payloads, potato denominators and sweetpotato capacity ratio")

import zipfile
from xml.etree import ElementTree as ET

for k, record in json.loads((root/"assays.json").read_bytes()).items():
    p = cache/k
    if not p.exists() and "--download" in sys.argv:
        with urllib.request.urlopen(record["url"],timeout=45) as response:
            result = response.read()
        assert hashlib.sha256(result).hexdigest() == record["sha256"]
        p.write_bytes(result)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == record["sha256"]
    with zipfile.ZipFile(p) as z:
        if k.endswith("S2.xlsx"):
            ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
            cells = {c.attrib["r"]:c.findtext(ns+"v") for c in
                     ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(ns+"c")}
            keys = [i for i in range(4,119) if cells.get(f"A{i}") is not None]
            assert len(keys) == 27 and all(cells.get(f"F{i}") is not None for i in keys)
        elif k=="895isa":
            assert b"EDEN ISS" in z.read("i_Investigation.txt")
        else:
            strings = ["".join(x.itertext()).lower() for x in ET.fromstring(z.read("xl/sharedStrings.xml"))]
            assert any("tuber" in s if "S8" in k else "leaf" in s for s in strings)
            assert not any(word in s for s in strings for word in ("solanine","chaconine","glycoalkaloid"))

area = D("11.2")
assert round(D("56.5")/area,2)==D("5.04")
assert round(D("56.5")*(1-D("0.841"))/area,2)==D("0.80")
assert [area*12*(a+b)/1000 for a,b in [(300,100),(450,150)]] == [D("53.76"),D("80.64")]
daily = D(400)*86400/1000000
for days,rate in [(126,D("32.46")),(147,D("31.87"))]:
    photons = daily*days
    dry = rate*days
    print(days,"days",photons,"mol/m2",dry,"dry g/m2",round(dry/photons,4),"g/mol")
assert round(D(5492)*D(".90")*D(".202")*D(".859")/150,2)==D("5.72")
assert [D(x)*1000 for x in (".03",".07",".02",".05")] == [30,70,20,50]
print("PASS: OSD-895 identity, OSD-750 S7/S8 labels, chamber, incident photons and digestible proxy")

# Unit checks only. No observations imputed from these synthetic examples.
def stock_mg(mg_per_kg, dry_g):
    if mg_per_kg is None or dry_g is None:
        return None
    return D(mg_per_kg)*D(dry_g)/1000


assert stock_mg(10,100) == stock_mg(5,200) == 1
assert stock_mg(12,50) < stock_mg(10,100)
assert stock_mg(12,None) is None
assert sources["20240001605"]["sha256"]=="c3f5e12e8763abebace1b818142d5535f21378a8f2a422ec68d6551e6a772676"
print("PASS: 27 S2 harvest records, concentration counterexamples and WILD identity")
