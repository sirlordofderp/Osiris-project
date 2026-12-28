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

Run `python verify.py PATH_TO_EMPTY_CACHE --download` from this directory with Python 3.11+ and a cache outside Git. Omit the flag for offline verification. The script checks the 28 source files, extracts allocations from the ISA protocol, counts treatment rows, and compares the result with the deposited CSV. Collection contexts and index values were manually reviewed against the cited sheets. The script verifies identity and structure, not the geological interpretation.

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

## FP-003 | Which minerals carry the elements?

The [NASA guide](https://ntrs.nasa.gov/citations/20240011783), pp. 30-31, Table 3, summarizes X-ray diffraction on 118 soils across three regions. Its five groups account for 100.00, 97.66 and 97.16 wt% in highlands, high-Ti mare and low-Ti mare respectively. Glass alone accounts for 27.77, 35.38 and 32.98 wt%. Its elemental composition is unresolved here. Even a complete sum of group masses leaves elemental partitioning open.

In [phases.csv](phases.csv), count each region and phase **once**. The group weight repeats for alternative ideal crystals. Element columns give grams per gram of the indicated pure formula, calculated from conventional atomic weights as atom count times atomic weight divided by formula mass. Zero means absent from that formula. Blanks mean unknown. These examples illustrate possible carriers, without estimating their proportions or bounding all substitutions. For example, the two olivine formulas assign different amounts of iron to the same group weight. No measured within-phase element fractions are assigned. The difference row preserves mass outside the five reported groups. Only individual formulas and the regional mass accounting close. FP-002 oxide totals cannot constrain these mixtures without matching material and analytical basis.

The [10084 sheet](https://curator.jsc.nasa.gov/lunar/lsc/10084.pdf) p. 1 reports 52% agglutinates in a 90-1000 micrometer particle mode. The [12070 sheet](https://curator.jsc.nasa.gov/lunar/lsc/12070.pdf) p. 2 reports 33% and 22% glass in the 37-62.5 and 62.5-125 micrometer McKay modes. These particle categories and size cuts cannot substitute for regional bulk XRD weights. The [70050 sheet](https://curator.jsc.nasa.gov/lunar/lsc/70050.pdf) describes mixed residue. No compatible 70051 plant-split phase inventory was identified.

## FP-005 | How much material passes each sieve?

In the [guide](https://ntrs.nasa.gov/citations/20240011783) p. 36 Table 9 the mean median diameter is 118.8 micrometers for highlands, 67.2 for high-Ti mare and 65.1 for low-Ti mare. [Regional quartiles](quartiles.csv) average sample quantiles. They cannot reconstruct a pooled curve or identify a specific plant pot.

[Graf, NASA RP-1265](https://ntrs.nasa.gov/citations/19930012474), PDF pp. 11-13, 19, 49, 313-314, supplies methods and four selected records. [Printed sieve data](sieves.csv) retain the source order. [Common bins](common-sieves.csv) use only exact shared cuts, descending from 10000 to 1 micrometer. Each listed bin sums mass retained at that cut and intervening screens below the previous cut. No interpolation. Listed finer mass sums subsequent rows. Passing mass adds the residual to 100%, following Graf's assumed 1% below 1 micrometer with printed rounding absorbed into that tail. The three ordered totals are within 0.02 percentage points of 99%. The tail is a convention, not an independent measurement.

| Split | Listed total wt% | Passing 20 micrometers with tail, wt% |
|---|---|---|
| 12070,166 | 98.99 | 21.40 |
| 64501,4 | 99.02 | 17.61 |
| 64501,6 | 99.00 | 22.56 |

The two highland splits straddle the Apollo 12 value. King and McKay used different methods, including a volume-to-weight assumption for fine particles in the McKay procedure. Keep both records separate. They cannot establish a terrain ranking. The 10084,79 table ends in 10, 70, 10 micrometers. Its 0.99 point residual is left unassigned and passing values are suppressed. Do not silently correct the scan. No 70051 match was found in the catalog text search. Neither Apollo 11 nor Apollo 12 record matches an OSD-476 listed split.

Run `python physical.py` here to check all four tables, or add `--write` to rebuild. Inputs are manual transcriptions checked against the pinned NASA publications. The source lock includes Graf for local verification. Only numerical observations and our calculations are deposited. Original source terms remain with the linked publications.

## FP-006 | Which iron measurements can follow the plants?

[Metal and maturity records](maturity.csv) cover two of three OSD-476 parents and zero of twelve listed plant splits. [Lunar Sourcebook Table 7.13, p. 320](https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter07.pdf#page=36) gives 10084,853 and 12070,104. Their broadest reported metallic iron values are 0.81 and 0.64 equivalent wt%, respectively. The table has no 70051 row. Its 70251 is a different soil.

- [Morris, NASA NTRS 19820038811](https://ntrs.nasa.gov/citations/19820038811) describes static magnetic and ferromagnetic resonance measurements. Metallic Fe columns a, b and c cover overlapping diameter ranges of 40-330, 40 to above 330, and approximately 20 to above 1000 angstroms. Never sum them. Their source contributions are modeled. These values cannot isolate metal formed locally from meteoritic or inherited metal.
- The magnetic maturity index divides resonance intensity by iron expressed as FeO. Table 7.13 reports arbitrary units for soil below 250 micrometers. Keep the Compendium and Morris value of 78 for 10084 separate from Graf's 48 for 10084,79 (PDF p. 19). The records do not identify the cause of this discrepancy.
- The particle modes from the Compendium sheets cited in FP-003 use different size windows. The 12070 sheet identifies glazed aggregates with the later agglutinate terminology. Retain reported modal percentages without assuming a mass basis or a matched Morris split. Neither this comparison nor the iron assays measure dissolution, root uptake or plant injury.

## FP-007 | How much dry material fills a given volume?

For an illustrative 10 L volume retaining typical upper 15 cm intercrater packing, the estimate is **14.5-15.5 kg**. At the 30-60 cm reference density it is **16.9-17.9 kg**. A repacked bed has unknown bulk density. For that case, use the dry mass per occupied volume at the actual packing state before assigning a mass.

[Table 9.4, p. 484](https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter09.pdf#page=10) supplies the four depth intervals and six returned-core ranges in [bed-mass.csv](bed-mass.csv). Multiply bulk density in g/cm3 by liters and 1000 cm3/L, then divide by 1000 g/kg. Bulk volume includes pores. Grain density would omit that space. The 1 L and 10 L examples are scaling choices. The overlapping depth averages are alternatives, never additive layers or confidence intervals.

Core ranges aggregate samples by mission and sampler. Their blank depths mean the summary does not pair a depth with each endpoint. [Figure 9.13, p. 491](https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter09.pdf#page=17) identifies the unusually dense Apollo 17 station 4 double core (74001 and 74002) with pyroclastic deposits. Do not attribute the mission maximum to 70051. Recovery can change packing and depth correspondence (pp. 488-492). None of these rows measures a sieved, watered or amended plant bed.

Run `python context.py` to check coverage, split exclusions and mass conversions. Use `--write` to rebuild bed-mass.csv. The two Lunar Sourcebook chapters are linked and hash-locked for verification. The NASA abstract supplies method context only. No publication files are redistributed.

## FP-008 | Can roots reach the pore space?

[Physical evidence](root-access.csv) supports a total pore-volume calculation only. At the estimated upper 15 cm packing, 10 L contains 5.0-5.4 L of combined internal and between-grain voids. At 30-60 cm the corresponding range is 4.2-4.6 L. Multiply volume by the porosity percentage divided by 100. The reported spreads are carried through as given. Internal voids may be disconnected. These volumes cannot be assigned to roots, irrigation storage or aeration.

- [NASA guide section 2.6](https://ntrs.nasa.gov/citations/20240011783) describes glass beads through irregular agglutinates and the change from microscopy to dynamic imaging. [Wilkerson et al.](https://doi.org/10.1016/j.icarus.2024.115963) addresses particle shape measurement. Keep the two optical roundness methods distinct.
- [Lunar Sourcebook](https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter09.pdf) Tables 9.2 and 9.5 supply shape averages and in situ porosity. Page 519 gives mean subgrade reaction of 8 kPa per cm of settlement from bootprints. This is a load and geometry dependent stiffness proxy. It cannot give root-tip resistance.
- The cited measurements lack a hydrated packing curve, connected pore-throat distribution, water retention versus suction and a matched root penetration test. The [OSD-476 paper](https://doi.org/10.1038/s42003-022-03334-8) documents plant growth, but no sample key links these geotechnical observations to individual plants. No accessible fraction can be estimated from this join.

## FP-009 | How much H, C, N and S was reported?

[RESOLVE Table 1](https://ntrs.nasa.gov/citations/20130012694) reports Apollo averages of 46, 124, 81 and 715 mg/kg respectively. [The ledger](volatiles.csv) preserves published plus/minus values without interpreting them as confidence limits. All concentrations are elemental mg/kg, numerically identical to micrograms per gram. The polar column is an extrapolation based on assumed enrichment. Sulfur was explicitly omitted there because of mineral binding. Never apply those polar numbers to Apollo plant material.

[Sourcebook Table A8.6](https://www.lpi.usra.edu/publications/books/lunar_sourcebook/pdf/Chapter08.pdf#page=117), pp. 473-474, groups soils with regolith breccias. [Mission summaries](srb.csv) preserve analysis counts and blank statistics. The table has no sulfur column. The Apollo 16 carbon interval printed as 312-280 in RESOLVE is unusable as ordered limits. The cited source gives 31-280 mg/kg across 58 analyses. Keep both records without silently repairing one or counting them as independent evidence.

RESOLVE pp. 4-6 discuss gases evolved during heating. Gas products cannot identify the starting chemical forms uniquely. Terrestrial contamination complicates the water signal and one heating study could not distinguish CO from nitrogen gas. No contamination correction or quantitative speciation is justified here. Hydrogen cannot be booked as recoverable water, carbon as humus, nitrogen as nitrate or sulfur as soluble sulfate. The data provide no measured root-available fraction.

Run `python access.py` to replay pore-volume arithmetic and check missing values, depth keys and Apollo 16 source differences. The two new PDFs are hash-locked for local review. The linked papers provide context only. Source publication rights remain with their holders.

## FP-010 | Can the plant records separate inventory, extraction and uptake?

**Twenty pots support a soil chemistry to harvest mass comparison. Zero have an individual tuber metal concentration linked through the published Table 1.** The [OSD-750 study](https://doi.org/10.26030/w56j-2d69) supplies a useful potato comparison in amended terrestrial materials. Its results cannot be assigned to Apollo soils.

| Source | What the number measures | Valid linkage |
|---|---|---|
| FP-002 and FP-003 | Bulk oxide equivalents in g/kg and modal groups in wt% | Regional or parent context only. No pot key. |
| [OSD-476](https://doi.org/10.26030/z80v-wn96) ISA | Arabidopsis treatments and molecular sample identifiers | No matched mineral availability or uptake assay in the inspected ISA. Shared JSC-1A naming does not identify a common pot or batch. |
| OSD-750 experiment 1, supplementary PDF p. 6, Table S6 | Nitric acid digestion, Al Cr Cu Fe Ni Zn in mg/kg soil. As Cd Co Pb below quantification. | 100%, 85%, 70% LMS with varying compost. One starting batch per treatment and pooled post-growth material. No individual pot linkage. |
| Experiment 2, Data S9 and soil dictionary | Mehlich-3 extraction, ICP-OES, Al Ca Cu Fe K Mg Mn P Zn in mg/kg soil. The worksheet does not explicitly specify a dry basis for these columns. | Four pre-growth batches and 20 individual post-growth pots. Table 2 reports grouped post-growth results. |
| Experiment 2, Table S7 transformed | Tuber mass in grams. Dry basis unspecified in this file. | Harvest sample to ISA source to S9 post-growth pot. |
| Experiment 2, Table 1 | Tuber ICP-OES, Al Cu Zn in mg/kg dry tissue, N=4 per reported group. As Cd Co Cr Ni Pb below quantification. | Treatment summaries only. No identity for individual tissue values. Concentration alone cannot give uptake mass. |

[Pot links](pot-links.csv) retain all 30 harvests. Each Table S7 Sample Name identifies one ISA row. Its Source Name identifies the pot. ADK, JSC, LHS, LMS and OPR each have four matches among five harvests. NUW has none. Unmatched harvests remain in the index, including zero masses. S9's ADK baseline is n.d. and the other baseline rows have no pot key. Never replicate them as paired observations.

[Post-growth means](extractable.csv) use the four matched soils per represented treatment, with 5% vermicompost by volume. For example, extractable P averaged 83.94 mg/kg in LMS and 23.18 in OPR. The remaining extractable pool integrates starting material, amendments and growth history. A larger residual cannot establish greater uptake or better performance. Comparing S6 digestion against S9 extraction as a ratio would mix experiments and methods. Below quantification does not mean zero or establish safety.

Run `python pots.py PATH_TO_CACHE` after verification, with openpyxl installed. Use `--write` to regenerate. All 216 elemental values are compared to the original S9 workbook by lab ID and submitter ID within six-place display rounding. See [source lock](sources.json) for eight OSD-750 downloads including the dictionary, ISA archive and three PDFs. Derived keys and summaries are published here. Source files remain at NASA under their original terms.

## FP-011 | What can the trace assays resolve?

[Sensitivity ledger](sensitivity.csv) covers both lunar columns in [NASA 19790019931](https://ntrs.nasa.gov/citations/19790019931), printed p. 54 Table 4, plus selected checks. Of 38 trace cells, 35 report values and three show dashes. For instance, U has a dash for 10084 and 1.6 ppm for 12070. As, Cd and Pb are absent from the trace panel. The less-than entries in the adjacent Mars columns cannot supply lunar detection limits.

The [10084 Compendium](https://curator.jsc.nasa.gov/lunar/lsc/10084.pdf) p. 5 Table 1b lists two Cd observations, 0.06 and 0.3 ppb, in distinct analytical columns. Treat ppm by mass as mg/kg and divide ppb by 1000. Retain the method differences and unknown split linkage. Neither value defines a detection limit.

The [OSD-750](https://doi.org/10.26030/w56j-2d69) supplementary Table S6 and Table 1 add ten analyte-by-table statements below quantification (BQL). Those statements describe soil digestion and dry tuber measurements respectively. Blank LOD and LOQ fields mean no numeric detection or quantification threshold in the cited table. Do not replace a blank, dash or BQL with zero. These observations cannot establish food safety.

## FP-012 | Which pH was measured?

[Hydration matrix](hydration.csv) separates the following observations.

- [OSD-476](https://doi.org/10.26030/z80v-wn96) ISA growth protocol records initial wetting resistance in Apollo 11 and 12 materials. The pH 5.7 describes the nutrient solution. No pH or conductivity of dry regolith, matched pore solution or mineral release rate follows from it.
- OSD-750 S6 reports one starting batch and one pooled endpoint per formulation. The table does not establish the S9 suspension method for S6. Its nitric-acid digestion provides no water-release rate.
- Experiment 2 S9 reports a 1:1 weight-to-volume suspension in deionized water for pH and electrical conductivity. Each available baseline is one batch. Post-growth values are arithmetic means of four pots, including arithmetic means of reported pH readings. For LMS-1E with 5% vermicompost, pH was 7.61 before growth and averaged 6.455 afterward. Conductivity was 0.4258 and 0.93865 dS/m respectively. This descriptive comparison cannot isolate weathering, plant activity or amendments. Mehlich-3 is a separate extraction. Counts of zero indicate missing records.

## FP-013 | Which simulant comparisons survive the identity check?

[Domain matrix](fidelity.csv) places study product names beside [NASA guide](https://ntrs.nasa.gov/citations/20240011783) reference rows. Oxides are reference wt% from Table 7, modal notes are selected entries from Table 5, and quartiles compare Tables 9 and 10. All numeric guide columns belong to the named guide reference. No manufacturer lot could be matched to the study inputs in the reviewed records.

- JSC-1A and OPRH4W30 match by product name. Both receive 88 in Table 8 for chemistry, yet their median size differences from their respective regional references are +64.0 and -71.9 micrometers. The guide attributes both size measurements to Clark at JSC ARES using laser diffraction. Regional references aggregate historical sieve data. These differences combine material and method effects. [ARES](https://ares.jsc.nasa.gov/projects/simulants/jsc-1-1a.html) also distinguishes JSC-1 from the later replication.
- LHS-1 and LMS-1 are contextual comparisons only for the E products. The guide warns that APL potassium oxide entries printed as zero could reflect unavailable or undetectable measurements. NA preserves that ambiguity. No NU-LHT-2M or 4M row substitutes for NUW-LHT-5M.
- OPRH4W30's three modal entries sum to 130%. Their categories cannot be treated as an exclusive mass partition. FeO reporting alone leaves iron redox unresolved. The hydration column refers to the study's amended material. No single fidelity score is assigned.

## FP-014 | What is known at the start?

[Initial state](initial-state.json) contains four OSD-476 protocol cases and five OSD-750 experiment 2 simulant formulations. Each case gives its material, scope, laboratory ID when available, nullable lot, source keys and values. Top-level units define the value fields. Source keys resolve to URLs, byte counts and SHA-256 hashes. A null means unknown or inapplicable. The ADK terrestrial comparator remains in the hydration table.

For Apollo 11 material 10084 the well protocol specifies 900 mg and the solution pH. The parent assay cannot populate a well's mineral totals. For LMS-1E, pre-growth S9 lab 15 supplies pH, conductivity, as-received moisture and nine extraction values. The lab ID identifies the tested sample only. NUW has no S9 starting analysis. No post-growth record is substituted.

Run `python baseline.py PATH_TO_CACHE` after the earlier checks with openpyxl installed. Add `--write` to regenerate these four files. Validation includes 72 S9 workbook comparisons, protocol identity, unit keys, missingness, the 95/5 nominal volume recipe and the independent 10084 oxide sum plus residual. The latter reconciles to 1000 g/kg by accounting identity. No case has a complete dry elemental mass balance. Manual PDF entries are transcriptions from the named tables. The added NASA report is hash-locked for local verification. Publication rights remain with the source holders.
