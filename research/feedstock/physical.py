"""FP-003 and FP-005. Regenerate CSVs with --write, otherwise compare."""
import csv
import io
import re
import sys
from decimal import Decimal as D
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")
root = Path(__file__).resolve().parent


def check(name, header, rows):
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(header.split())
    writer.writerows(rows)
    path = root / name
    if sys.argv[1:] == ["--write"]:
        path.write_bytes(buf.getvalue().encode())
    assert path.read_text() == buf.getvalue(), name


# Guide Tables 3 and 9, separate regional aggregates.
regions = {
    "Highlands": ("7.92 59.05 5.11 0.15 27.77", "24.1 118.8 386.2"),
    "High-Ti Mare": ("26.79 19.42 5.80 10.27 35.38", "25.1 67.2 194.6"),
    "Low-Ti Mare": ("24.97 28.46 6.89 3.86 32.98", "24.4 65.1 182.1"),
}
models = {
    "pyroxene": ["MgSiO3", "FeSiO3", "CaMgSi2O6"],
    "plagioclase": ["CaAl2Si2O8", "NaAlSi3O8"],
    "olivine": ["Mg2SiO4", "Fe2SiO4"],
    "ilmenite": ["FeTiO3"],
    "glass": [None],
    "unresolved": [None],
}
mass = dict(zip("Fe Ti Mg Ca Al Na Si O".split(), map(D,
    "55.845 47.867 24.305 40.078 26.9815385 22.98976928 28.085 15.999".split())))
matrix, quartiles = [], []
for region, (modes, sizes) in regions.items():
    weights = list(map(D, modes.split()))
    weights.append(100 - sum(weights))
    assert len(weights) == 6 and min(weights) >= 0
    for (phase, formulas), weight in zip(models.items(), weights):
        for formula in formulas:
            fractions = [None] * len(mass)
            if formula:
                parts = re.findall(r"([A-Z][a-z]?)(\d*)", formula)
                assert "".join(e+n for e,n in parts) == formula
                terms = {e: mass[e]*int(n or 1) for e,n in parts}
                fractions = [terms.get(e, D(0))/sum(terms.values()) for e in mass]
                assert abs(sum(fractions)-1) < D("1e-20")
                fractions = [f"{x:.7f}" for x in fractions]
            basis = "difference" if phase == "unresolved" else "XRD_mean"
            matrix.append([region, phase, basis, weight, formula, *fractions])
    q = list(map(D, sizes.split()))
    assert 0 < q[0] < q[1] < q[2]
    quartiles.append([region, *q])
check("phases.csv", "region phase basis group_wt_pct ideal_formula " + " ".join(mass), matrix)
check("quartiles.csv", "region mean_Q25_um mean_Q50_um mean_Q75_um", quartiles)

# Graf, PDF page numbers. Printed order preserved even for invalid sizes.
records = {
    "10084,79": (19, "10000 4000 1000 500 250 100 75 37 27 16 10 70 10",
                 "0.00 0.00 10.99 5.35 6.43 13.86 8.41 17.33 12.87 12.38 5.45 2.97 2.97"),
    "12070,166": (49, "10000 1000 841 420 250 177 150 125 105 74 53 44 37 30 20 1",
                  "0.00 0.00 2.77 5.15 7.13 7.52 2.77 3.56 4.95 7.72 6.53 8.32 4.36 8.51 9.31 20.39"),
    "64501,4": (313, "10000 4000 2000 1000 841 420 250 177 150 125 105 74 53 44 37 30 20 10 1",
                "0.00 4.18 4.17 4.91 2.01 6.91 8.07 6.37 3.34 3.97 4.04 6.70 5.33 4.45 3.26 7.12 7.56 7.30 9.33"),
    "64501,6": (314, "10000 4000 2000 1000 500 250 150 90 75 45 20 15.60 7.80 3.90 1",
                "0.00 4.18 4.17 4.91 8.56 8.77 8.09 9.93 3.44 9.92 15.47 6.70 9.79 3.86 1.21"),
}
raw, curves = [], {}
for sample, (page, screens, values) in records.items():
    sizes, held = [list(map(D, s.split())) for s in (screens, values)]
    assert len(sizes) == len(held) and min(held) >= 0
    gap = 100 - sum(held)
    ordered = all(a > b for a,b in zip(sizes, sizes[1:]))
    assert gap == D({"10084,79":"0.99", "12070,166":"1.01", "64501,4":"0.98", "64501,6":"1.00"}[sample])
    status = "tail_assumed"
    if ordered:
        assert sizes[-1] == 1 and abs(gap-1) <= len(held)*D("0.005")
    if not ordered:
        status = "invalid_order"
    running = D(0)
    for i, (size, value) in enumerate(zip(sizes, held), 1):
        running += value
        lo = hi = None
        if ordered:
            lo, hi = sum(held[i:]), 100 - running
            assert 0 <= lo <= hi <= 100 and hi - lo == gap
            curves.setdefault(sample, {})[size] = (lo, hi)
        raw.append([sample, page, status, gap, i, size, value, lo, hi])
check("sieves.csv", "split pdf_page status tail_or_gap_pp row um held_pct listed_finer_pct passing_pct_with_tail", raw)
cuts = sorted(set.intersection(*(set(c) for c in curves.values())), reverse=True)
assert cuts == [10000, 1000, 250, 150, 20, 1] and len(curves) == 3
bins = []
for sample, curve in curves.items():
    previous = D(100)
    for size in cuts:
        lo, hi = curve[size]
        bins.append([sample, size, previous-hi, lo, hi])
        previous = hi
    assert previous + sum(row[2] for row in bins if row[0] == sample) == 100
check("common-sieves.csv", "split um listed_bin_pct listed_finer_pct passing_pct_with_tail", bins)
print("PASS: regional modes and quartiles, ideal fractions, 3 ordered curves, 6 shared cuts")
