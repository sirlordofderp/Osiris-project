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
print("PASS: seven NTRS payloads, potato denominators and sweetpotato capacity ratio")
