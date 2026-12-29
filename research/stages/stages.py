"""FP-055/056. Synthetic controls for a single documented bed history."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Event:
    study: str
    bed: str
    lot: str
    day: int
    observed: frozenset


# Each edge requires the previous state on the same lineage.
needs = {
    "G0": {"baseline", "inputs"},
    "G1": {"survival", "positive_reserve_adjusted_lower_bound"},
    "G2": {"post_removal_function", "repeat_challenge", "matched_control"},
    "G3": {"successor_dry_yield", "matched_control", "closed_input_record"},
    "G4": {"edible_export", "food_suitability"},
    "R": {"organ_dry_stock", "measured_recovery", "balanced_export"},
}


def gaps(path, route):
    assert len(path) == len(route)
    missing = set()
    for i, (state, event) in enumerate(zip(route, path)):
        missing.update((state, x) for x in needs[state] - event.observed)
        for field in ("study", "bed", "lot"):
            if not getattr(event, field) or getattr(event, field) != getattr(path[0], field):
                missing.add((state, field))
        if i and event.day <= path[i-1].day:
            missing.add((state, "chronology"))
    return missing


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for route in [("G0","G1","G2","G3","G4"), ("G0","G1","R")]:
        path = [Event("control","bed1","lot1",i,frozenset(needs[s])) for i,s in enumerate(route)]
        assert not gaps(path,route)
        for i, state in enumerate(route):
            for field in needs[state]:
                broken = path.copy()
                broken[i] = replace(path[i],observed=path[i].observed-{field})
                assert gaps(broken,route) == {(state,field)}
        for change in (dict(study="elsewhere"),dict(bed="bed2"),dict(lot=""),dict(day=0)):
            assert gaps(path[:-1]+[replace(path[-1],**change)],route)
    print("PASS: two synthetic routes, single omissions, identity and chronology controls")
