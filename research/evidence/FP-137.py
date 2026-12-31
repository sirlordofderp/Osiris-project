"""Reconstruct nominal schedules from the published 1991 abstract."""
from fractions import Fraction
from itertools import product

responses = {(12,400):(39,34), (12,800):(27,19), (24,400):(9,9), (24,800):(-9,-9)}
cells = list(product(["Norland","Russet Burbank","Denali"], [350,1000], responses))
assert len(cells) == 24
groups = {}
for h, flux in responses:
    daily = Fraction(h*3600*flux, 10**6)
    groups.setdefault(daily, []).append((h,flux))
    print(h, flux, float(daily), float(90*daily), responses[h,flux])
pairs = [v for v in groups.values() if len(v)>1]
assert pairs == [[(12,800),(24,400)]]
a,b = pairs[0]
delta = tuple(x-y for x,y in zip(responses[a], responses[b]))
assert delta == (18,10)
print("Percentage point contrasts", delta)
