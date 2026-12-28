"""FP-010. Run after verify.py with the same cache. Requires openpyxl."""
import csv
import io
import sys
import zipfile
from pathlib import Path
from statistics import mean
from openpyxl import load_workbook
from verify import read, sources, D

if not __debug__:
    raise SystemExit("Enable assertions")
cache = Path(sys.argv[1])


def source(suffix):
    key, = [k for k in sources if k.endswith(suffix)]
    return read(cache, key, False)


def rows(suffix):
    return list(csv.DictReader(io.StringIO(source(suffix).decode("utf-8-sig"))))


def save(name, header, values):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header.split())
    w.writerows(values)
    path = D / name
    if "--write" in sys.argv:
        path.write_bytes(buf.getvalue().encode())
    assert path.read_text() == buf.getvalue()


isa = zipfile.ZipFile(io.BytesIO(source("750-ISA.zip")))
samples = list(csv.DictReader(io.StringIO(isa.read("s_OSD-750.txt").decode()), delimiter="\t"))
raw = load_workbook(io.BytesIO(source("S9.xlsx")), data_only=True, read_only=True)
sheet = list(raw.active.values)
elements = "Al Ca Cu Fe K Mg Mn P Zn".split()
assert list(sheet[3][5:14]) == elements
assert sheet[4][0] == "ADK pre-growth" and set(sheet[4][1:]) == {"n.d."}
labs = {str(r[1]):r for r in sheet[5:] if r[1] is not None}
soil = rows("Data9_TRANSFORMED.csv")
assert len(labs) == len(soil) == len({r["lab_id"] for r in soil}) == 24
post, pre = {}, {}
for r in soil:
    record = labs[r["lab_id"]]
    assert record[0] == r["submitter_sample_id"]
    for el, v in zip(elements, record[5:14]):
        key = "mehlich3_" + el.lower()
        assert r[key+"_unit"] == "milligram per kilogram"
        assert abs(float(r[key])-v) <= 0.00000051
    if r["growth_stage"] == "post-growth":
        assert r["sample_basis"] == "individual pot"
        post[r["Source Name"]] = r
    else:
        assert r["growth_stage"] == "pre-growth" and r["Source Name"] == "Not Applicable"
        pre[r["substrate_code"]] = r["lab_id"]
assert len(post) == 20 and set(pre) == {"LHS","LMS","OPR","JSC"}
links = []
for h in rows("TableS7_TRANSFORMED.csv"):
    sample = h["Sample Name"]
    row, = [r for r in samples if r["Sample Name"] == sample]
    pot = row["Source Name"]
    group = h["treatment"]
    assert pot == "EXP2_" + group + "_" + h["replicate"]
    assert h["tuber_mass_unit"] == "gram" and float(h["tuber_mass"]) >= 0
    soil_row = post.get(pot, {})
    if soil_row:
        assert soil_row["substrate_code"] == group and soil_row["replicate"] == h["replicate"]
    links.append([group,pot,sample,soil_row.get("lab_id"),"matched" if soil_row else "no_S9"])
assert len(links) == len({r[1] for r in links}) == 30
assert set(post) <= {r[1] for r in links}
save("pot-links.csv", "group ISA_source S7_ISA_sample S9_post_lab_id status", sorted(links))
summary = []
for g in sorted({l[0] for l in links}):
    subset = [r for r in post.values() if r["substrate_code"] == g]
    assert len(subset) == (0 if g == "NUW" else 4)
    means = [round(mean(float(r["mehlich3_"+e.lower()]) for r in subset), 2)
             if subset else None for e in elements]
    summary.append([g,pre.get(g),len(subset),*means])
save("extractable.csv", "group pre_batch_lab_id post_pots " + " ".join(elements), summary)
print("PASS: 216 soil values, 4 baseline batches, 20 matched pots, 10 harvests without S9")
