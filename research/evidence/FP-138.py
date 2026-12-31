"""Name-level intersections only. Row keys follow the crosswalk."""
early = {"Norland","Superior","Norchip","Russet Burbank","Kennebec"}
stands = {"Norland","Russet Burbank"}
factorial = stands | {"Denali"}
modern = {"Modoc"}
assert early & factorial == stands
assert (early | stands | factorial).isdisjoint(modern)
assert {0,15,30}.isdisjoint({5})
print(sorted(early & stands & factorial), "Historical-to-modern cultivar overlap:", len(early & modern))
