"""FP-011 to FP-014. Replay against verify.py's cache. Pass --write to regenerate."""
import csv
import io
import json
import sys
import zipfile
from decimal import Decimal as D
from pathlib import Path
from statistics import mean

from openpyxl import load_workbook
from verify import read, sources

if not __debug__:
    raise SystemExit("Enable assertions")
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])


def emit(name, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    fields = header.split()
    w.writerow(fields)
    for row in rows:
        assert len(row) == len(fields)
        w.writerow(row)
    path = root / (name + ".csv")
    if "--write" in sys.argv:
        path.write_bytes(buf.getvalue().encode())
    assert path.read_text() == buf.getvalue()


def key(suffix):
    k, = [s for s in sources if s.endswith(suffix)]
    return k


def data(k):
    return read(cache, k, False)


# NTRS 19790019931, p.54 Table 4. Preserve dashes separately from omitted elements.
elements = "Ba Rb Sr Th U Zr Nb Y La Ce Pr Nd V Cr Co Ni Cu Zn Ga".split()
trace = []
for parent, values in [
    ("10084", "134 2.96 164.8 2.5 - 318 18 99 21 58 10 33 36 1850 34 230 33 37 4"),
    ("12070", "350 6.33 143.3 6.6 1.6 512 30 111 29 62 - - 91 2080 45 186 6 6 2.5"),
]:
    for e, v in zip(elements, values.split(), strict=True):
        trace.append(["trace T4", parent, "XRF", e, "ppm", v,
                      "dash" if v == "-" else "reported", None if v == "-" else D(v)])
    for e in ["As", "Cd", "Pb"]:
        trace.append(["trace T4", parent, "XRF", e, "ppm", "", "not_listed", None])
for author, method, value in [("Wakita70", "INAA", "0.06"), ("Morrison70", "various", "0.3")]:
    trace.append(["10084 T1b " + author, "10084", method, "Cd", "ppb", value,
                  "reported", D(value)/1000])
for table, matrix, method, metals in [
    ("S6", "pooled post or batch pre soil", "nitric digestion", "As Cd Co Pb"),
    ("T1", "dry tuber", "ICP-OES", "As Cd Co Cr Ni Pb"),
]:
    for e in metals.split():
        trace.append(["OSD750 " + table, matrix, method, e, "mg/kg", "", "BQL", None])
assert sum(r[6] == "reported" for r in trace) == 37
assert all((r[-1] is None) == (r[6] != "reported") for r in trace)
emit("sensitivity", "source matrix method element unit printed status mg_kg LOD_mg_kg LOQ_mg_kg",
     [r + [None, None] for r in trace])

s9 = key("Data9_TRANSFORMED.csv")
isa = zipfile.ZipFile(io.BytesIO(data("isa"))).read("i_Investigation.txt").decode()
assert "pH 5.7" in isa and "Apollo 11 and 12 samples were hydrophobic" in isa
soil = list(csv.DictReader(io.StringIO(data(s9).decode("utf-8-sig"))))
raw = list(load_workbook(io.BytesIO(data(key("S9.xlsx"))), data_only=True, read_only=True).active.values)
labs = {str(r[1]): r for r in raw[5:] if r[1] is not None}
assert len(soil) == len(labs) == 24
for r in soil:
    for field, original in zip(("moisture", "ph", "ec"), labs[r["lab_id"]][2:5]):
        assert abs(D(r[field])-D(str(original))) <= D("0.00000051")
wet = []
for s in ("10084", "12070", "70051", "JSC-1A"):
    wet.append(["476 ISA", s, "growth", "initial resistance" if s in ("10084","12070")
                else "wetted", None, "5.7", None, None, "unmeasured"])
for stage, vals in [("pre", ("7.9 0.73", "7.37 1.24", "7.06 2.03")),
                    ("post", ("6.39 0.92", "5.22 2.91", "5.18 2.55"))]:
    for pct, pair in zip((100,85,70), vals):
        wet.append(["750 S6", f"{pct}% LMS-1E", stage, "batch" if stage=="pre" else "pooled",
                    1, None, *pair.split(), "digestion only"])
for group in ("ADK","JSC","LHS","LMS","OPR","NUW"):
    for stage in ("pre-growth","post-growth"):
        subset = [r for r in soil if r["substrate_code"] == group and r["growth_stage"] == stage]
        metrics = [mean(D(r[k]) for r in subset) if subset else None for k in ("ph","ec")]
        wet.append(["750 S9", group, stage, "1:1 DI suspension", len(subset), None,
                    *metrics, "Mehlich-3 only" if subset else "missing"])
emit("hydration", "source material stage context n_records input_pH substrate_pH EC_dS_m release_proxy", wet)

# Guide Tables 5, 7, 9 and 10. Product references, never experimental lots.
products = {"JSC":"JSC-1A", "LHS":"LHS-1E", "LMS":"LMS-1E", "OPR":"OPRH4W30", "NUW":"NUW-LHT-5M"}
guide = {
    "JSC": ("JSC-1A", "Low-Ti Mare", "46.8 1.8 16.4 11.4 8.7 10.0 3.2 0.8",
            "54.5 129.1 260.6", "26.67 glass", "Clark 2021"),
    "LHS": ("LHS-1", "Highlands", "50.2 2.5 23.9 3.2 1.9 15.4 3.0 NA",
            "38.6 85.3 165.2", "24.7 glass", "SDL 2022 + APL 2021"),
    "LMS": ("LMS-1", "Low-Ti Mare", "46.9 4.5 24.2 3.2 2.4 15.2 2.8 NA",
            "56.2 113.3 247.1", "32 glass", "SDL 2022 + APL 2021"),
    "OPR": ("OPRH4W30", "Highlands", "48.1 0.2 30.3 1.7 1.1 15.2 2.3 0.1",
            "21.5 46.9 128.4", "30 agglutinates + 90 anorthosite + 10 basalt", "Clark 2021"),
}
with (root/"quartiles.csv").open() as f:
    lunar = {r["region"]:D(r["mean_Q50_um"]) for r in csv.DictReader(f)}
matrix = []
for code, product in products.items():
    if code in guide:
        ref, terrain, oxides, sizes, phase, method = guide[code]
        q = list(map(D, sizes.split()))
        assert q[0] < q[1] < q[2]
        match = "name only" if product == ref else "different product"
        row = [ref, match, terrain, *oxides.split(), phase, method, *q, q[1]-lunar[terrain]]
    else:
        row = ["", "no exact reference"] + [None]*15
    matrix.append([code, product, *row, "unknown", "unknown", "S9 suspension" if code!="NUW" else "unknown"])
emit("fidelity", "code product guide_reference identity terrain SiO2 TiO2 Al2O3 FeO MgO CaO Na2O K2O "
     "modal_note_wt_pct PSD_source Q25_um Q50_um Q75_um Q50_minus_region_um lot_match redox hydration", matrix)

# Explicit nullable state. Reference chemistry never substituted for a study input.
isa750 = key("750-ISA.zip")
protocol = zipfile.ZipFile(io.BytesIO(data(isa750))).read("i_Investigation.txt").decode()
assert "each amended with 5% (v/v) vermicompost" in protocol
assert "900 mg of each regolith sample" in " ".join(isa.split())
assert all(name in protocol for name in products.values())
analytes = "al ca cu fe k mg mn p zn".split()
units = dict(input_pH="pH", suspension_pH="pH", EC="dS/m", moisture="percent as received",
             portion="mg", vermicompost="percent v/v", native_dry_pH="pH", release="mg/kg",
             dry_bulk_density="g/cm3", elemental_total="mg/kg", iron_redox_ratio="ratio")
units.update({"mehlich3_"+a:"mg/kg substrate" for a in analytes})
cases = []
for name in ["10084", "12070", "70051", "JSC-1A"]:
    obs = dict.fromkeys(units)
    obs.update(portion=900, input_pH=5.7)
    cases.append(dict(id="476/"+name, material=name, scope="growth well protocol",
                      kind="Apollo" if name.isdigit() else "simulant", lot=None,
                      sources=["isa"], lab_id=None, values=obs))
for code, name in products.items():
    obs = dict.fromkeys(units)
    obs["vermicompost"] = 5
    batch = [r for r in soil if r["growth_stage"]=="pre-growth" and r["substrate_code"]==code]
    assert len(batch) == int(code != "NUW")
    lab = None
    if batch:
        r, = batch
        lab = r["lab_id"]
        assert r["Source Name"] == "Not Applicable"
        obs.update(suspension_pH=float(r["ph"]), EC=float(r["ec"]), moisture=float(r["moisture"]))
        for a in analytes:
            k = "mehlich3_" + a
            obs[k] = float(r[k])
    cases.append(dict(id="750/EXP2/"+code, material=name, scope="pre-growth formulation",
                      kind="amended simulant", lot=None, sources=[isa750,s9,key("S9.xlsx"),
                      key("soil-characterization_DataDictionary.csv")], lab_id=lab, values=obs))
# Verify FP-002 nominal mass closure without assigning the assay to a well.
with (root/"oxide-input.csv").open() as f:
    oxide = next(r for r in csv.DictReader(f) if r["material"] == "10084")
with (root/"closure.csv").open() as f:
    balance = next(r for r in csv.DictReader(f) if r["material"] == "10084")
total = sum(D(v) for k,v in oxide.items() if k not in ("scope","material","published_sum"))
assert total == D(balance["sum_wt_pct"])
assert total*10 + D(balance["gap_g_kg"]) == 1000
assert len({r["id"] for r in cases}) == 9
for case in cases:
    v = case["values"]
    assert set(v) == set(units) and v["native_dry_pH"] is None
    assert (v["suspension_pH"] is not None) == (case["lab_id"] is not None)
    assert all(v[k] is None for k in ("elemental_total","release","iron_redox_ratio"))
    if case["kind"] == "amended simulant":
        assert 95 + v["vermicompost"] == 100 and v["portion"] is None
    else:
        assert v["portion"] == 900 and v["vermicompost"] is None
    assert v["EC"] is None or v["EC"] >= 0
    assert v["moisture"] is None or 0 <= v["moisture"] <= 100
used = sorted({k for case in cases for k in case["sources"]})
state = dict(schema_version=1, units=units, sources={k:sources[k] for k in used}, cases=cases,
             mass_closure="unknown: no matched complete dry elemental inventory")
for k in used:
    data(k)
path = root/"initial-state.json"
if "--write" in sys.argv:
    path.write_text(json.dumps(state,indent=2,allow_nan=False)+"\n",encoding="utf-8")
assert json.loads(path.read_bytes()) == state
print("PASS: 56 trace records, 72 workbook checks, 22 hydration rows, 5 products, 9 states")
