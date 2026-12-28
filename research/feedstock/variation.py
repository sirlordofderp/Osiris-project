"""Replay FP-004 with python variation.py. Pass --write to rebuild."""
import csv
import io
import sys
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parent


def read(name):
    with (root / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


missions = {r["sample"]: r["mission"] for r in read("materials.csv")
            if r["workshop"] == "yes"}
soil = [r for r in read("oxide-input.csv") if r["scope"] == "soil"]
samples = {r["material"]: r for r in soil}
assert len(soil) == len(samples) == len(missions) == 9 and samples.keys() == missions.keys()
areas = {m: sorted(s for s in missions if missions[s] == m)
         for m in sorted(set(missions.values()))}
assert list(map(len, areas.values())) == [1, 2, 1, 2, 2, 1]
oxides = list(soil[0])[2:-1]
assert len(oxides) == 10
buf = io.StringIO()
out = csv.writer(buf, lineterminator="\n")
out.writerow(["source", "unit", "area", "oxide", "n", "ids", "values_wt_pct",
              "min", "max", "span_pp"])


def report(source, unit, area, oxide, ids, values):
    low, high = min(values), max(values)
    assert len(set(ids)) == len(ids) == len(values)
    out.writerow([source, unit, area, oxide, len(ids), "|".join(ids),
                  "|".join(map(str, values)), low, high,
                  high - low if len(ids) > 1 else ""])


for oxide in oxides:
    means = []
    for area, ids in areas.items():
        values = [Decimal(samples[s][oxide]) for s in ids]
        report("workshop", "parent", area, oxide, ids, values)
        means.append(sum(values) / len(values))
    report("workshop", "area_mean", "all", oxide, areas, means)

# NASA Lunar Sample Compendium, both Table 1 p.4, Laul80 columns only.
# Preserve digits printed in each table, including 67461 K2O.
laul = {
    "64501": "45.3 0.37 27.7 4.2 4.9 17.2 0.44 0.1 0.056",
    "67461": "45 0.29 29.2 4.2 3.9 17.6 0.43 0.055 0.055",
}
order = "SiO2 TiO2 Al2O3 FeO MgO CaO Na2O K2O MnO".split()
assert list(laul) == areas["16"] and order == oxides[:-1]
for i, oxide in enumerate(order):
    values = [Decimal(row.split()[i]) for row in laul.values()]
    for s, v in zip(laul, values):
        printed = Decimal(samples[s][oxide])
        assert abs(v - printed) <= Decimal(5).scaleb(printed.as_tuple().exponent - 1)
    report("compendium_Laul80", "parent", "16", oxide, laul, values)

path = root / "variation.csv"
if sys.argv[1:] == ["--write"]:
    path.write_bytes(buf.getvalue().encode())
assert path.read_text() == buf.getvalue()
print("PASS: 60 within-area summaries, 10 between-area ranges, 9 overlapping assay checks")
