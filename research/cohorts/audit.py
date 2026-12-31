"""Run python audit.py CACHE --download then rerun offline without --download."""
import csv, hashlib, io, json, sys, urllib.request, zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
import openpyxl

if not __debug__:
    raise SystemExit("Enable checks")
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(parents=True,exist_ok=True)
lock = json.loads((root/"lock.json").read_bytes())
for name,(url,digest) in lock.items():
    file = cache/name
    if file.exists():
        b = file.read_bytes()
    elif "--download" in sys.argv:
        with urllib.request.urlopen(url,timeout=60) as r:
            b = r.read()
    else:
        raise FileNotFoundError(name)
    assert hashlib.sha256(b).hexdigest() == digest,name
    if not file.exists():
        file.write_bytes(b)


def source(match):
    name, = [k for k in lock if match in k]
    return cache/name


def records(z, term):
    k, = [x for x in z.namelist() if term in x]
    return list(csv.DictReader(io.StringIO(z.read(k).decode("utf-8-sig")),delimiter="\t"))


def table(term):
    with source(term).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


z = zipfile.ZipFile(source("750-ISA"))
samples = records(z,"s_OSD-750")
keys = {r["Sample Name"]:r["Source Name"] for r in samples}
assert len(keys)==len(samples)==173 and {r["Characteristics[cultivar]"] for r in samples}=={"Modoc"}
for assay,n in zip(("transcription","germination","photosynthesis","metabolite-profiling","image-analysis"),(17,57,22,40,54)):
    observed = records(z,assay)
    assert len(observed)==n and all(r["Sample Name"] in keys for r in observed)
print("201: 173 sample IDs, one cultivar, five assay classes")
