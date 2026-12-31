"""Audit named endpoint overlap, not a test of statistical significance."""
full = {"Myles","Nash","Sierra","BL1","BL2","BL4","BL7","BL9","BL10","BL11"}
partial = {"Quinn","Royal","BL3","BL5","BL6","BL8"}
biomass = {"Quinn","BL4","BL5","BL6","BL8"}
assert len(full | partial)==16 and not full & partial
assert 5*len(full)+4*len(partial)==74
assert full & biomass == {"BL4"}
assert {"BL3","BL8"} & biomass == {"BL8"}
print("74/80 implied established. Only BL4 overlaps the biomass and 100% groups.")
