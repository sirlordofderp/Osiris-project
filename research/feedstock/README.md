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

## FP-002 · Elemental accounting · 2026-12-28

[Transcribed oxide values](oxide-input.csv) · [Signed balances](closure.csv) · [Element equivalents](element-equivalents.csv) · [Calculation and checks](inventory.py)

**The reported oxides do not generally close a one-kilogram mass budget.** The eight regional oxides sum to 99.84% (highlands), 99.23% (high-Ti mare) and 98.81% (low-Ti mare). For low-Ti mare, the unallocated equivalent is 11.90 g/kg, or 11.05–12.75 g/kg under the display-rounding assumption below. The guide's general greater-than-99% description cannot be applied to all three displayed rows. No missing element can be identified from that difference.

The workshop table adds MnO and Cr₂O₃. Seven of nine soil sums exceed 100% even at the lower rounding limit. The other two span 100%. For example, 12001 totals 101.17% from its entries versus a printed 101.0%. These are published assay equivalents, which may include analytical, reporting and oxidation-state conventions. The calculation does not diagnose the cause. Negative gaps invalidate a literal closed mixture under the stated model. Do not normalize, invent a negative component or infer absence of unlisted elements.

### Interpretation and reproduction

1. Input follows the guide Table 6 (PDF 43) and workshop Table 1 (PDF 19), including displayed trailing zeros. Source keys are guide and assay in sources.json. Original scans were checked against machine text, including aluminum, sodium, potassium and chromium subscripts. The workshop is a secondary compilation citing Laul and Papike (1980) and Laul et al. (1978). It gives no per-cell error model.
2. One wt% represents 10 g/kg. For oxide EₐOᵦ multiply this mass by aM(E)/(aM(E)+bM(O)). Fixed conventional molar masses are explicit in the script. Oxygen is a formal balance component, not evidence of free oxygen or measured redox state. FeO for 10084 corresponds to 122.815 g Fe-equivalent/kg nominally. This cannot be assigned to the four allocations or interpreted as extractable Fe.
3. Conditional limits vary each printed wt% by half its last displayed place independently. These are sensitivity bounds for the listed equivalents only, not confidence intervals or physical stock guarantees. Nominal equivalents sum exactly before output rounding. Lower and upper displays round outward. Gap equals 1000 minus listed oxide g/kg, with low and high limits reversed on subtraction. The printed sum is compared separately in percentage points. Never add the gap to plant nutrition or sum regional and sample evidence.
4. Run `python inventory.py` here to regenerate in memory and check both outputs. Checks cover all 12 nominal sums, 114 oxide inputs, 126 element rows including oxygen equivalents, display precision, sample IDs and exact stoichiometric closure. Use `--write` only to regenerate files. Unreported elemental stocks, analytical errors, bioavailability and crop effects remain unknown.

## FP-004 | How much variation does a landing-area average hide?

Keep the sample ID when selecting a feedstock. For example, the Apollo 12 mean of 16.3 wt% FeO describes neither parent. The two samples differ in collection location and depth context, so these data cannot isolate a depth effect.

| Apollo area | Distinct workshop parents | FeO wt% | Observed span in percentage points |
|---|---|---|---|
| 11 | 10084 | 15.8 | unknown |
| 12 | 12001, 12033 | 17.2, 15.4 | 1.8 |
| 14 | 14163 | 10.5 | unknown |
| 15 | 15221, 15271 | 11.3, 12.8 | 1.5 |
| 16 | 64501, 67461 | 4.2, 4.2 | 0 at printed precision |
| 17 | 70009 | 17.1 | unknown |

Across six landing areas, equal-parent arithmetic means range from 4.2 to 17.1 wt% FeO. Apollo 17 is represented by a drill section with an unresolved interval. The comparison cannot estimate population variance, rank terrain uniformity or supply an assay for 70051. Within each area, the pairs represent different collection contexts [documented here](materials.csv). No repeated sampling of a single homogeneous plot is established. No regional averages, allocation counts or repeated assays enter the six means. FP-002 closure warnings apply throughout.

**Source check.** Compare the [workshop](https://ntrs.nasa.gov/citations/19910016787) Table 1 against the Laul80 columns in NASA's [64501](https://curator.jsc.nasa.gov/lunar/lsc/64501.pdf) and [67461](https://curator.jsc.nasa.gov/lunar/lsc/67461.pdf) sheets, both PDF p. 4 Table 1. These are attributed assay values from compilations. The original lab records were not independently verified. All 18 shared entries agree within half a workshop display unit. The K2O span is 0.045 percentage points in the Compendium and 0.04 in the workshop. Both series describe the same two parents. Count them once. Exclude separate size fractions and the station average.

Run `python variation.py` to verify [variation.csv](variation.csv), or add `--write` to regenerate. Each row lists IDs and values in matching order. Parent rows use sample IDs, area means use mission numbers. Singleton min and max identify the observation and a blank span indicates missing variation. Extra decimal places in means reflect arithmetic only.
