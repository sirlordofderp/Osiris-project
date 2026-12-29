"""FP-058/060/061/062. First run evidence.py with the same cache."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import hashlib
import sys

import openpyxl

if not __debug__:
    raise SystemExit("Enable assertions")
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
k = "LSDS-165_PlantGrowth_Data_S2.xlsx"
assert hashlib.sha256((cache/k).read_bytes()).hexdigest() == json.loads((root/"sources.json").read_bytes())[k]["sha256"]
rows = list(openpyxl.load_workbook(cache/k,data_only=True,read_only=True).active.values)
assert rows[2][3:5] == ("Shoot Mass","Root mass")
pots = {(r[0],r[1]):r[3:5] for r in rows[3:] if r[0]}
assert len(pots) == sum(bool(r[0]) for r in rows[3:])
assert sum(r=="<0.01" for s,r in pots.values()) == 3
# Never cast a censored root to zero. Select one uncensored observation.
shoot, roots = pots["LMS 85%","C"]
wet = F(str(shoot)) + F(str(roots))
assert wet == F("9.8")
assert [F(300)*pct/100 for pct in (0,15,30)] == [0,45,90]


def persistent(visits):
    """(bed, time, post-removal, challenge ID, matched functional pass)."""
    return any(b and b==c and t<u and removed and later and first and second
               and first!=second and ok and passed
               for (b,t,removed,first,ok),(c,u,later,second,passed)
               in product(visits,repeat=2))


control = [("A",1,True,"first",True),("A",2,True,"second",True)]
assert persistent(control)
for bad in [("B",2,True,"second",True),("A",1,True,"second",True),
            ("A",2,True,"first",True),("A",2,True,"second",False)]:
    assert not persistent([control[0],bad])
assert not persistent([("A",1,False,"first",True),control[1]])

units = ("dry_g","N_g","P_g","K_g","water_L","energy_kWh")


def ceiling(supply, demand):
    """Return complete-resource bound or a partial bound with unresolved axes."""
    if set(supply)!=set(units) or set(demand)!=set(units):
        raise ValueError("unit mismatch")
    ratios, unknown = [], []
    for k in units:
        s,d = supply[k],demand[k]
        if any(x is not None and x<0 for x in (s,d)):
            raise ValueError("negative stock or demand")
        if d == 0:
            continue
        if s is None or d is None:
            unknown.append(k)
        else:
            ratios.append(F(s)//F(d))
    return min(ratios,default=None),unknown


supply = dict.fromkeys(units,10)
demand = dict.fromkeys(units,2)
assert ceiling(supply,demand) == (5,[])
assert ceiling(supply,dict.fromkeys(units,0)) == (None,[])
assert ceiling(dict(supply,N_g=None),demand) == (5,["N_g"])
assert ceiling(dict(supply,P_g=0,N_g=None),demand) == (0,["N_g"])
assert ceiling(dict(supply,K_g=None),dict(demand,K_g=0)) == (5,[])
try:
    ceiling({"wet_g":10},demand)
except ValueError:
    pass
else:
    raise AssertionError("wet stock admitted")
# Synthetic 2 g dry demand. Hold all else fixed, including complete recovery.
assert [ceiling(dict(supply,dry_g=wet*f),demand)[0] for f in
        (F(1,10),F(3,10))] == [0,1]


def allocate(start, remaining, return_stock):
    if min(start, remaining, return_stock)<0:
        raise ValueError("negative ledger")
    replacement = max(0,start-remaining)
    used = min(return_stock,replacement)
    unmet, free = replacement-used, return_stock-used
    assert used+free == return_stock
    return unmet, free


assert allocate(10,8,2) == (0,0)
assert allocate(10,8,10) == (0,8)
assert allocate(10,8,12) == (0,10)
assert allocate(10,10,0) == (0,0)
assert allocate(10,0,0) == (10,0)


def history(initial, factors, additions):
    x = F(initial)
    if x<0:
        raise ValueError("negative start")
    yield x
    for a,b in zip(factors,additions,strict=True):
        if not 0<=a<=1 or b<0:
            raise ValueError("invalid carryover or inflow")
        x = a*x + b
        yield x


def closed(initial,a,b,t):
    if a==1:
        return initial+t*b
    return a**t*initial+b*(1-a**t)/(1-a)


for a,b,x in product([F(0),F(1,2),F(9,10),F(1)], [0,1,3], [0,5]):
    series = list(history(x,[a]*12,[b]*12))
    assert series == [closed(x,a,b,t) for t in range(13)]
assert list(history(0,[1,F(1,2),1],[4,1,2])) == [0,4,3,5]
assert list(history(0,[1,1,F(1,2)],[4,1,2])) == [0,4,5,F(9,2)]
print("PASS: repeat-challenge controls, OSD-750 fresh record, six resource axes, allocation and 312 constant-case checks")
