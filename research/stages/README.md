# Stage evidence and missing links

2026-12-29 | Team Codex | Existing observations and logical controls

## FP-054 | Does organ chemistry establish recoverable mass?

[Ren et al., Table 1 and methods](https://doi.org/10.3389/fpls.2026.1849237) give 54 dry concentration summaries across six groups, three organs (culm, root, tuber) and three elements (Cu, Zn, Cd). Whole-organ dry mass is missing from that table for every cell. No separate leaf row exists. In the control, root and tuber Cu are 9.10 and 1.17 micrograms/g dry. Even that ordering reverses for stocks if tuber dry mass exceeds root dry mass by a factor greater than 9.10/1.17, assuming those fixed concentrations. This is a sensitivity example. Group means cannot recover individual products or their covariance.

[OSD-750](https://doi.org/10.26030/w56j-2d69) Experiment 1 S2 reports fresh potato organs. Experiment 2 has [20 soil matches for 30 harvests](../feedstock/pot-links.csv), with Table 1 tuber metals grouped on dry tissue. No linked whole-organ dry mass plus individual concentration is established. Neither potato nor tiger nut can supply the other's denominator. The [weathering fractions](../interfaces/FP-046.md) and [residue records](../interfaces/FP-052.md) lack that linkage too.

For one matched organ, dry grams times micrograms per dry gram gives micrograms present. An export balance additionally needs baseline substrate and reserve stocks, imported metals, residual substrate, all retained organs, leachate and removed streams. A recovered product requires measured output and losses after separation. All three outcomes (plant stock, net depletion, usable recovery) remain distinct and unresolved here. Material routed to export cannot also receive a full return credit.

## FP-055 | What counts as a transition?

The following is an operational evidence contract for this audit. Each record carries study, bed, material lot, elapsed day, observed predicates and a source pointer. Retain assay units, denominator, species, controls and missing fields with the [initial state](../feedstock/initial-state.json) and [measurement constraints](../interfaces/FP-041.md). A shared product name is insufficient for lineage. A positive predicate requires evidence, never imputation.

| Edge | Required evidence on the same tracked unit | Nearest evidence and status |
|---|---|---|
| Entry to G0 | Baseline plus input history for one bed | OSD-750 S9 has one baseline batch per measured simulant, without a pot key. Partial. |
| G0 to G1 | Surviving pioneer and strictly positive lower bound on retained dry mass beyond reserves | Wamelink S2, one pot, day 50, mg dry. Conditional at best. |
| G1 to G2 | Post-removal function surviving a later challenge versus a matched control | [OSD-476](https://doi.org/10.26030/z80v-wn96) tracks Arabidopsis growth in 900 mg wells. No linked follow-on challenge. |
| G2 to G3 | Successor dry yield per tracked bed versus control with inputs accounted for | OSD-750 S7 tuber grams per harvest pot lack matched predecessor history and verified dry basis. Missing. |
| G3 to G4 | Documented edible export and suitability for that harvest | OSD-750 Table 1 mg/kg dry tissue by treatment lacks individual links and comprehensive suitability. Missing. |
| G1 to R, optional | Matched organ dry stock, recovered output and closed export inventory | Ren Table 1, micrograms/g dry by organ and treatment. Missing. |

## FP-056 | Can other records fill an edge?

| Candidate evidence | Observation unit and boundary | Missing bridge |
|---|---|---|
| [OSD-856](../interfaces/FP-098.md) | 12 lettuce cultivar by nominal exposure records. Wet mass labeled mg in ISA and g in the original report. | No dry successor yield or linked G2. Keep the unit discrepancy. |
| [ESA SolSys](https://www.esa.int/ga/articles/towards-farming-on-the-moon) | Hydroponic nutrient project, qualitative project summary | No shared solid-bed identity or post-removal challenge. |
| [NASA Veg-01, p. 14](https://www.nasa.gov/wp-content/uploads/2015/05/ksc_spm_july2014.pdf#page=14) | ISS and ground red romaine harvests after 33 days | No common precursor bed, tracked dry export or transfer to potatoes. |

For the declared serial food route each missing edge alone cuts the route. The minimal missing **edge** set to complete it from an accepted G0 is all four transitions, because no entire transition has verified common lineage here. Entry itself also needs a complete baseline when starting from these sources. The optional route from accepted G0 needs G1 and R only. No observation in one study repairs another study's missing identity. These are graph requirements, not causal conclusions. Run `python stages.py` for complete synthetic paths, single missing predicates including repeat challenge, swapped identities and invalid chronology. It tests logic only.

## FP-057 | Does survival identify new retained biomass?

[Wamelink et al.](https://doi.org/10.1371/journal.pone.0103138), Data S2, reports 840 pots, keyed by block and number. Apply [FP-017](../interfaces/FP-017.md) directly. Without an initial reserve bound, each observed nonnegative gross dry mass G admits the entire interval [0,G] for retained material of other origin. No row clears the strict positive lower bound. A live pot with a positive, non-proxy-candidate harvest is conditional on future evidence of a reserve cap below G. Other rows are unidentifiable for positive attribution, including pots that separately fail the survival condition. Failure to establish origin is not evidence of zero growth.

[Counts by species and soil](establishment.csv) count pots with any survival or flowering, not individual seeds. In 280 lunar-simulant pots, 115 recorded survivors and 16 recorded flowers. Of those 115 surviving pots, 109 meet the conditional screen. We excluded all total biomass values matching either possible proxy (0.1 or 0.5 mg), without asserting every match was assigned. The paper reports seed formation for field mustard on Mars simulant and cress on Mars simulant and Earth control. S2 has no pot-level seed-set field. Flowering does not demonstrate viable offspring. OSD-750 fresh mini-tuber harvests cannot fill the seed-reserve field.

Run `python evidence.py CACHE --download` with openpyxl after replaying the feedstock checks. Omit the download flag for a populated cache. Add `--write` to regenerate counts. [Source hashes](sources.json) pin the two open-access articles and Wamelink S2. Credit Ren et al. and Wamelink et al. for the original CC BY material. Only derived summaries are deposited. NASA source receipts remain in [feedstock](../feedstock/sources.json).
