"""Check source scope and calculate dry mass scenarios from Table 9.4."""
import csv
import io
import sys
from decimal import Decimal as D
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")
root = Path(__file__).resolve().parent


def rows(name, key):
    with (root / name).open() as stream:
        data = list(csv.DictReader(stream))
    mapping = {row[key]: row for row in data}
    assert len(mapping) == len(data)
    return mapping


materials = rows("materials.csv", "sample")
plants = rows("allocations.csv", "material")
modes = rows("maturity.csv", "parent")
assert plants.keys() == modes.keys() and len(modes) == 3
for parent, row in modes.items():
    if parent == "70051":
        assert not any(list(row.values())[1:])
        continue
    assert D(row["Is_FeO_arb_lt250um"]) == D(materials[parent]["Is_FeO"])
    assert row["morris_split"] not in plants[parent]["listed_splits"].split()
    a, b, c = [D(row[f"Fe0_{k}_eq_wt_pct"]) for k in "abc"]
    assert 0 < a <= b <= c
    assert 0 < D(row["particle_mode_pct"]) <= 100

# Lunar Sourcebook p.484. Each interval is a separate scenario.
intervals = [
    ("intercrater", "0-15", "1.45", "1.55"),
    ("intercrater", "0-30", "1.53", "1.63"),
    ("intercrater", "30-60", "1.69", "1.79"),
    ("intercrater", "0-60", "1.61", "1.71"),
    ("Apollo 15 core tubes", "", "1.36", "1.85"),
    ("Apollo 15 drill cores", "", "1.62", "1.93"),
    ("Apollo 16 core tubes", "", "1.40", "1.80"),
    ("Apollo 16 drill cores", "", "1.47", "1.75"),
    ("Apollo 17 core tubes", "", "1.57", "2.29"),
    ("Apollo 17 drill core", "", "1.74", "1.99"),
]
buf = io.StringIO()
out = csv.writer(buf, lineterminator="\n")
out.writerow("source_group depth_cm packing low_g_cm3 high_g_cm3 volume_L low_kg high_kg".split())
for group, depth, low, high in intervals:
    packing = "in situ estimate" if depth else "returned core estimate"
    for litres in (1, 10):
        masses = [D(rho)*litres*1000/1000 for rho in (low, high)]
        assert 0 < masses[0] < masses[1]
        out.writerow([group, depth, packing, low, high, litres, *masses])
path = root / "bed-mass.csv"
if sys.argv[1:] == ["--write"]:
    path.write_bytes(buf.getvalue().encode())
assert path.read_text() == buf.getvalue()
print("PASS: 2 parent comparisons, 0 metallic-iron split matches, 20 mass scenarios")
