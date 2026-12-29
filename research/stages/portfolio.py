"""FP-063 to FP-066. Exact proxy controls."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Enable assertions")
vol = (0,45,90)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def certify(y):
    # At 2 slots and 90 mL, the equal split and two middle slots are vertices.
    # With increasing endpoints, a dual line through either pair of tight tiers
    # suffices. Reject assumptions outside this case.
    a,b,c = y
    assert 0 <= a <= b <= c
    price = max((b-a)/45,(c-a)/90)
    x = (1,0,1) if a+c >= 2*b else (0,2,0)
    assert min(x)>=0 and sum(x)<=2 and dot(x,vol)<=90
    assert all(a+price*v>=q for v,q in zip(vol,y))
    assert dot(x,y) == 2*a+90*price
    return x,a,price,dot(x,y)


def reserve(y, floor):
    x,a,p,best = certify(y)
    if floor>best:
        return None
    if floor<=2*a:
        return F(90)
    # Linear interpolation between two zero-volume slots and the optimum.
    t = (floor-2*a)/(best-2*a)
    plan = [2*(1-t)+t*x[0],t*x[1],t*x[2]]
    assert dot(plan,y) == floor and dot(plan,vol) == 90*t
    return 90-dot(plan,vol)


def exact(values):
    return tuple(F(str(v)) for v in values)


example = exact((1,3,7))
assert certify(example)[-1] == 8
assert certify(exact((1,5,7)))[-1] == 10
assert reserve(example,5)==45 and reserve(example,9) is None
assert reserve(example,0)==90 and reserve(example,8)==0
assert reserve(exact((2,2,2)),4)==90

# FP-065. Compare both admissible pairs against their coordinate envelope.
joint = [(1,3),(3,1)]
box = list(product((1,3),repeat=2))
def feasible(pair):
    return min(pair)>=2


assert not any(map(feasible,joint)) and any(map(feasible,box))
assert not all(map(feasible,joint)) and not all(map(feasible,box))
# A separate substitutable-resource test with common units.
assert min(map(sum,joint))==4 and min(map(sum,box))==2

# FP-066. Fixed decision scenarios before inspecting any source outcomes.
# Coordinates: usable returned dry stock, N stock, reserve-adjusted establishment.
cases = [(None,True,True),(None,True,None),(True,None,True),
         (None,True,True),(True,True,None),(False,None,None)]
# The two dry-only cases use distinct demands (maintenance and expansion).
def decision(row):
    return False if False in row else None if None in row else True


def resolutions(axis):
    counts = []
    for answer in (False,True):
        total = 0
        for row in cases:
            if decision(row) is not None or row[axis] is not None:
                continue
            updated = list(row)
            updated[axis] = answer
            total += decision(updated) is not None
        counts.append(total)
    return counts


assert list(map(resolutions,range(3))) == [[3,2],[1,1],[2,1]]
print("PASS: exact primal/dual, reservation, joint support and decision controls")
