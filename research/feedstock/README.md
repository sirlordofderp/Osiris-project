# Which lunar material is the starting point?

**FP-001 · 2026-12-28 · Operation Osiris · Source audit**

Use three distinct reference levels. The question determines which one is appropriate.

| Question | Evidence unit | Valid use |
|---|---|---|
| What did plants encounter? | [OSD-476](https://doi.org/10.26030/z80v-wn96), [Paul et al.](https://doi.org/10.1038/s42003-022-03334-8) | Three Apollo parent materials, four listed allocations each. JSC-1A is a separate terrestrial comparator. |
| Which soil chemistry is available by ID? | [NASA workshop compilation](https://ntrs.nasa.gov/citations/19910016787), printed p. 11, Table 1 | Nine soil IDs. Only 10084 intersects the three plant-study IDs. The assay and plant allocations still differ. |
| What regional compositions can stress-test a budget? | [NASA simulant guide Rev A](https://ntrs.nasa.gov/citations/20240011783), p. 33, Table 6 | Three published regional means for highlands, high-Ti mare and low-Ti mare. No sample membership, weighting or dispersion inferred. |

## Material identity and limits

[Collection map](materials.csv) · [Allocation list](allocations.csv) · [Exact source URLs and SHA-256](sources.json)

The collection map gives Lunar Sample Compendium PDF pages, counted from one. The sheet field selects the record in sources.json. Blank depth or maturity means unresolved for this material. The maturity index Is/FeO describes the referenced material's exposure history. It supplies no measurement of plant-available iron.

- Apollo 11 sample 10084 combines surface scoops. Apollo 12 sample 12070 is contingency material. Neither is a controlled depth profile. The 15 cm depth for Apollo 12 sample 12033 belongs only to that separate soil.
- Apollo 17 sample 70051 is the fine material associated with 70050, the residue of a bag containing mixed fragments and adhering soil. The [collection record](https://curator.jsc.nasa.gov/lunar/lsc/70050.pdf) rules out a unique terrain assignment. Keep the paper's qualitative immature designation separate from a numerical index. The drill-core ID 70009 cannot substitute for it.
- For Apollo 16, the maturity index of 61 is attributed to parent 64500 in the [64501 sheet](https://curator.jsc.nasa.gov/lunar/lsc/64501.pdf). No separate 64501 maturity assay is inferred.
- The OSD-476 investigation description lists nominal 1 g allocations of material under 1 mm. Sample metadata describe growth-medium quantities separately. The protocol's ordering does not link an individual split to a plant. Four allocations do not constitute four independent lunar sites.
- No study row here establishes a south-polar feedstock, a measured ice inventory, an unamended crop outcome or a site-specific resource estimate. Preserve unknowns until a site, depth, material fraction and measurement are available together.

## Verification

Run `python verify.py PATH_TO_EMPTY_CACHE --download` from this directory with Python 3.11+ and a cache outside Git. Omit the flag for offline verification. The script checks the 14 source files, extracts allocations from the ISA protocol, counts treatment rows, and compares the result with the deposited CSV. Collection contexts and index values were manually reviewed against the cited sheets. The script verifies identity and structure, not the geological interpretation.

NASA data remain at their originating repositories. Follow OSDR use and citation terms and the individual records' credits. No original PDFs or study archive are redistributed. OpenAI Codex assisted with source retrieval, comparison, code and documentation. The result is an evidence inventory, pending human scientific review.
