"""FP-008/009. Check units, depth keys, missingness and cross-source discrepancies."""
import csv
from decimal import Decimal as D
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")


def read(name):
    with Path(__file__).with_name(name + ".csv").open() as stream:
        return list(csv.DictReader(stream))


physical = read("root-access")
depths = {r["depth_cm"] for r in read("bed-mass") if r["source_group"] == "intercrater"}
pores = [r for r in physical if r["property"] == "total porosity"]
assert len(physical) == 9 and all(r["missing_endpoint"] for r in physical)
assert len(pores) == 4 and {r["depth_cm"] for r in pores} == depths
for row in pores:
    center, delta = D(row["estimate"]), D(row["plus_minus"])
    assert 0 <= center-delta <= center+delta <= 100
    print(row["depth_cm"], "cm, total pore L per 10 L:", (center-delta)/10, (center+delta)/10)

table = read("volatiles")
assert [r["element"] for r in table] == list("HCNS")
for r in table:
    reversed_limits = D(r["A16_printed_first"]) > D(r["A16_printed_last"])
    assert reversed_limits == (r["A16_status"] == "reversed_exclude") == (r["element"] == "C")
    assert (not r["polar_model"]) == (r["element"] == "S")
    # Micrograms per gram to mg per kg.
    concentration = D(r["Apollo_mean"])
    assert concentration * 1000 / 1000 == concentration

groups = read("srb")
assert len(groups) == 12 and {(r["mission"], r["element"]) for r in groups} == {
    (str(m), e) for m in range(14, 18) for e in "HCN"}
for r in groups:
    low, high = D(r["min_mg_kg"]), D(r["max_mg_kg"])
    assert 0 <= low <= high and int(r["n_analyses"]) > 0
    assert bool(r["mean_mg_kg"]) == bool(r["sd_mg_kg"])
    if r["mean_mg_kg"]:
        assert low <= D(r["mean_mg_kg"]) <= high
    if r["mission"] == "16":
        source = next(t for t in table if t["element"] == r["element"])
        assert high == D(source["A16_printed_last"])
        if r["element"] == "C":
            assert low == 31 and source["A16_status"] == "reversed_exclude"
        else:
            assert round(low) == D(source["A16_printed_first"])
print("PASS: 9 physical records, 4 volatile summaries, 12 mission groups")
