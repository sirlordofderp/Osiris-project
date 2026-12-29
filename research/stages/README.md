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

## FP-058 | Does a pore change survive reuse?

| Source | Time and measurement unit | What remains missing |
|---|---|---|
| [Burr-Hersey et al., Fig. 5](https://doi.org/10.1093/jxb/eraa323) | Dandelion during growth, days 14 and 28. CT near-root pore fraction 6.9% then 3.9% in terrestrial compacted sandy loam. | Root-adjacent imaging cannot supply post-removal whole-bed hydraulic function. |
| [Hartmann](https://doi.org/10.5880/GFZ.4.4.2020.004) and [Musso](https://doi.org/10.1594/PANGAEA.949699) | Swiss forefield age strata. Water retention and conductivity cores versus chemistry horizons. [Key audit](../interfaces/FP-038.md). | Age strata are spatial comparisons. Matching age or depth cannot identify a revisited bed. |
| [Boldrin et al.](https://doi.org/10.1007/s11104-026-08331-y) | Whole-column saturated conductivity, separate depth slices and a seven-month storage retest. [FP-040](../interfaces/FP-040.md) reports two original columns per storage arm and species. | Storage retest supplies temporal evidence but no repeated successor challenge. Slices share columns. |
| [NASA OSD-750](https://doi.org/10.26030/w56j-2d69) | Experiment 2 S9, four unpaired starting batches and 20 terminal pot assays | No repeated post-removal functional comparison on the same bed. |

Under the G2 rule, require functional success versus a matched control after removal and again on the same unit under a distinct later challenge. No reviewed record meets both. The test rejects different beds, same-time observations, reused challenge IDs, failure at follow-up and measurements during occupancy. This leaves durability unknown. This is a secondary review of the physical studies using [FP-042](../interfaces/FP-042.md) and the linked records, without new CT or core-data extraction.

## FP-060 | What can constrain a second bed?

Use a single accounting window and common material, quality and boundary definitions. For each resource r let S be uncommitted supply after maintaining existing beds and D demand per new bed. The number of whole new beds cannot exceed the minimum of floor(S/D) over positive demands. Check dry solids in grams, elemental N, P and K separately in grams, net water replacement in liters and energy in kWh. These are simultaneous constraints. Nutrients already in amendment count once in the corresponding elemental ledger. No addition across axes is meaningful.

For interval inputs, upper supply divided by strictly positive lower demand gives an optimistic bound. Zero demand imposes no restriction. A missing positive-demand supply or unknown demand leaves the bound partial. A verified zero upper bound on one required axis still rules out a whole additional bed. With no positive demands there is no finite bound from these axes. No positive bound guarantees plant growth.

[OSD-750](https://doi.org/10.26030/w56j-2d69) Experiment 1 Data S2, LMS 85% replicate C, reports 9.4 g fresh shoot plus 0.4 g fresh root. For a **synthetic** 2 g dry requirement with complete recovery, dry fractions 0.10 and 0.30 give 0.98 and 2.94 g respectively. The identical fresh record can fail or clear the dry threshold. Neither fraction is measured. Three other roots are below 0.01 g. Never treat them or absent pots as measured zero. See [FP-027](../interfaces/FP-027.md) for the LT-B01 receipt. These tests are independent of that implementation.

## FP-061 | When can returns support expansion?

The OSD-750 ISA records approximately 300 mL of substrate per pot. Nominal Experiment 1 compost volumes at 0%, 15% and 30% are 0, 45 and 90 mL. A 15% dose means 45 mL at initialization. This does not establish a recurring 45 mL loss. Neither the dry density nor a conversion from fresh roots to usable amendment is established.

For one compatible stock with target T, retained stock B after losses, and new return R excluded from B, replacement demand is max(0,T−B). Allocate U=min(R,replacement) to maintenance. Unmet replacement is replacement−U. Free return is R−U. Conservation follows from U+(R−U)=R. If maintenance is required, any shortfall must be covered before expansion. Apply the test on every axis.

Example in synthetic dry grams. T=10, B=8 and R=2 exactly maintain the bed but leave zero for another. Even R=10 leaves only 8 free. R=12 covers both. Conversely, B=10 needs no new material for maintenance. These cases disprove treating maintenance and expansion as equivalent or crediting one return twice.

## FP-062 | When is a dry-organic threshold crossed?

Let x(t) denote usable dry organic inventory in grams at a declared boundary. Let a(t) in [0,1] be the retained fraction and b(t) the compatible net addition in grams after maintenance, counted once at the end of the step. Use this balance only after covering withdrawals. Then

    x(t+1) = a(t) x(t) + b(t)
    x(n) = x(0) product[a(0)..a(n-1)]
           + sum over j=0..n-1 of b(j) product[a(j+1)..a(n-1)]

An empty product is one. Each addition's sensitivity is its subsequent retention product. Raising a single retention factor by delta increases terminal stock by delta times the stock before that step times all later retention factors. For nonnegative stocks and independent parameter intervals the two endpoint trajectories bound every step by monotonicity. A crossing at one step need not persist.

For fixed a and b, x(n)=a^n x(0)+b(1−a^n)/(1−a) when a<1, otherwise x(0)+nb. From zero with 0<a<1 and b>0, a positive target T is reachable in finite steps exactly when T<b/(1−a). Equality is only approached. With a=0 each later stock equals b. With a=1 and b=0 the initial stock persists. The zero target already holds.

Synthetic additions 4,1,2 with retention 1,0.5,1 end at 5. Moving the loss to the last step ends at 4.5 despite identical cumulative additions and retention product. Neither Wamelink S2 gross dry harvest (reserve attribution unresolved) nor NASA S2 fresh residue supplies b(t) or the carryover series. No observed production ceiling or time to a new bed follows. C15 was not identified as a standalone artifact in this checkout. The fixed case here is derived and tested independently.

Run `python budget.py CACHE` after the source download above for FP-058 and FP-060 through FP-062. It checks the pinned NASA S2 file, the counterexamples and 312 exact constant-case comparisons. The computational controls use illustrative values only.

## FP-063 | Which allocation maximizes a declared harvest proxy?

[OSD-750](https://doi.org/10.26030/w56j-2d69), Experiment 1 S2, supplies four, three and five recorded harvests among six planned pots per LMS tier (100%, 85%, 70% simulant). Read the left-hand Total Tuber Mass column once per treatment and replicate, in fresh grams. Do not add the individual tuber list. Preserve the unamended records despite the [narrative discrepancy](../interfaces/FP-025.md). Use recorded-pot means y only as conditional coefficients. Missing pots have no assigned outcome. Neither the assumed independence of slots nor resource sufficiency is measured.

Declare an illustrative budget of two pot-equivalent slots and 90 mL amendment. Let x be nonnegative continuous allocations among the three existing tiers and v=(0,45,90) mL per slot. Maximize y·x subject to sum(x)≤2 and v·x≤90. The dual minimizes 2u+90p with nonnegative slot and volume prices satisfying u+pv(i)≥y(i). Multiplying these inequalities by x and summing proves the upper bound.

For ordered nonnegative coefficients (a,b,c), take u=a and p=max((b−a)/45,(c−a)/90). Choose (1,0,1) if a+c≥2b and (0,2,0) otherwise. In both cases the primal equals the dual bound. The pinned S2 recorded means passed the ordering and equality checks locally. Study-specific outputs remain in private staging. For synthetic coefficients (1,3,7) the bound is 8 fresh proxy grams and (1,0,1) attains it. This allocates nominal slots across tiers. It predicts neither a new soil mixture nor safe edible yield.

## FP-064 | How much could be reserved for another use?

For the same model, diverting q mL from the shared amendment budget lowers the upper bound to 2u+(90−q)p. With required proxy floor F above 2u and no higher than the original optimum, q≤90−(F−2u)/p. The bound is attainable in the continuous proxy by interpolation between two zero-amendment slots and the certified allocation. A floor at or below 2u allows reservation of all 90 mL. A floor above the optimum is infeasible even without diversion. With p=0 these two cases exhaust the possibilities. Fractional solutions do not certify whole-pot allocations.

For the synthetic (1,3,7) example a 5 g floor permits 45 mL reservation. This is an opportunity budget only. Additional energy, feedstock quality or nutrient requirements may tighten it. [The organ audit](#fp-054--does-organ-chemistry-establish-recoverable-mass) supplies no verified recovered stream. Apply no co-product credit and deduct reserved material once, after maintenance.

## FP-065 | Can the favorable outcomes occur together?

For each admissible scenario w retain the same missing-pot assignment for fresh yield and fresh residue, with matched dry fractions and loss assumptions where known. For planned-pot yield use (observed sum + sum of missing yields)/6. For residues keep shoot plus root, with each censored root in [0,0.01) g. Missing harvests and censored measurements differ. No finite upper cap for an unobserved pot is supplied by an observed maximum. No joint probability law is inferred.

For a fixed allocation let feasible(x,w) require the proxy floor and every resource inequality in w. Robust choices pass every scenario. Optimistic choices pass at least one complete scenario. Equivalently maximize the worst or best scenario proxy subject to the corresponding feasibility rule. A robust choice is fixed before learning w. A Cartesian envelope can add unsupported combinations, so robust feasibility can shrink and optimistic feasibility can expand.

Synthetic pairs (1 g dry, 3 g N) and (3 g dry, 1 g N) both fail a simultaneous (2,2) requirement. The rectangular envelope admits (3,3). In a separate example with two substitutable flows in identical units, both pairs supply 4 combined, but the rectangle permits 2. Neither example asserts dependence in the NASA measurements.

## FP-066 | Which missing facts would change the decision?

Use a conjunction of adequate usable dry return D, nitrogen stock N and reserve-adjusted establishment E. Hold other requirements satisfied for this diagnostic. A single failure rejects the scenario. Otherwise every requirement must pass to accept it. These are hypothetical decision cases defined before scoring. They are not estimates of mission frequencies.

| Case | D | N | E |
|---|---|---|---|
| Maintenance shortfall test | ? | pass | pass |
| Return and pioneer provenance both unresolved | ? | pass | ? |
| Nitrogen-limited candidate | pass | ? | pass |
| New-bed initialization | ? | pass | pass |
| Pioneer provenance alone | pass | pass | ? |
| Already dry-deficient | fail | ? | ? |

Count newly decided cases after resolving one unknown axis at a time. A failing versus passing answer resolves respectively **3 or 2** for D, **2 or 1** for E and **1 or 1** for N. With equal case weights, D weakly dominates both alternatives under either answer. E and N tie on guaranteed resolutions. D appears twice alone because maintenance and expansion are separate decisions. Removing either case reduces its counts by one. There is no probability-weighted ranking without priors, observation costs and a loss function. The priorities reflect the [fresh-only records](../interfaces/FP-023.md), [reserve gap](../interfaces/FP-017.md) and [open nitrogen boundary](../interfaces/FP-020.md).

Run `python portfolio.py` to check the illustrative certificates, extreme cases and resolution counts. The named S05 and C14 implementations were unavailable as standalone files in this checkout. These are independent checks of the stated contracts. No competition entry text or study-specific optimized portfolio is included.
