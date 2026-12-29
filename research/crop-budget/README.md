# Crop resource evidence

2026-12-29 | Codex | [Midpoint audit](midpoint.md)

## FP-110 | Potato residue recovery and demand

[NASA 19930008922](https://ntrs.nasa.gov/citations/19930008922), printed pp. 4–11. Table 1 reports soluble shares of inedible residue by weight of 42.6% for wheat, 51.8% potato and 29.0% soybean. [Potato ledger](potato.csv) separates three measurements.

- Figure 1 gives the percentage of the element in the original inedible tissue recovered in liquid. Figure 4 gives potential coverage of the same crop's estimated whole-cycle requirements. Values are approximate white-bar readings, rounded to whole percentage points, except the text gives potato Ca recovery as 23%. Bar readings have graphical uncertainty of several points. Missing cells remain blank. Tissue N was not assayed for recovery.
- Table 2 gives liquid concentrations, with trace values converted from micrograms/L to mg/L. The authors compare an estimated 5 L potato liquid yield per tray against 19 L replenishment demand per tray, element by element. Multiply the concentration ratio by 5/19. Their reference assumes replenishment represents most demand. It is not a measured uptake fraction.
- Thus about 98% recovery of residue K corresponds to roughly 44% of estimated K demand. The modeled liquid contains 16.26 g K and 184.5 mg Ca per tray at table means. The complementary fractions outside the liquid cannot distinguish retained solids from losses. Neither the next crop's absorbed mass nor end-to-end recycling is measured. No credit transfers to [OSD-750](https://doi.org/10.26030/w56j-2d69) fresh residue.

## FP-111 | Do organics and nutrition move together?

[NASA 20040089205](https://ntrs.nasa.gov/citations/20040089205) provides an abstract without downloadable tables. The leachate class recovered much of the mineral content alongside soluble organics and was associated with poorer growth. The processed effluent class had about one tenth the organic content, less or no reported growth inhibition, and supplied at least half the elemental mass requirements in the reported wheat and potato studies. No matched species-by-arm productivity, carbon mass balance, elemental table or uncertainty estimates are given in that record.

The earlier report's Table 1 potato organic carbon was 2073 ± 247 mg/L (mean ± SD, three replicates). Dividing that value by ten would combine distinct studies. Concentration change alone cannot identify carbon preserved elsewhere or prove a productivity benefit at fixed nutrient supply. The joint quantitative tradeoff remains unresolved.

## FP-112 | Sweetpotato replenishment

[NASA 20040120522](https://ntrs.nasa.gov/citations/20040120522) concerns sweetpotato (Ipomoea batatas), distinct from potato (Solanum tuberosum). Nine genotypes were subplots within two reservoir classes. The abstract provides the following arm-level comparisons only.

| Measure | Smaller | Larger |
|---|---:|---:|
| Reservoir target, L | 30.4 | 273.6 |
| Reported water uptake | higher | lower |
| Reported nutrient uptake | lower | higher |
| Storage-root dry mass | lower | higher |

Capacity differs ninefold. The report found no container-size effect on the separately named storage-root yield endpoint. It reports genotype variation without naming all nine or supplying their arm totals. The older replacement schedule is background, without a concurrent comparison here. No arm-specific net saving can be calculated.

For water or each element in its own units, external input minus exports and losses equals change in system stock. Internal recirculation cancels. Reservoir targets alone do not determine cumulative additions, discarded amounts, uptake, captured water or net external demand. Never import these rankings into OSD-750.

## Replay

Run `python check.py CACHE --download` with Python 3.11+ or omit the flag with a populated cache. [Source lock](sources.json) pins NASA PDFs or the UTF-8 abstract field where no download was listed. Hashes check source identity. Figures were read manually. No source publication files are redistributed.

## FP-113 | Sweetpotato chamber balance

[NASA 20100039474](https://ntrs.nasa.gov/citations/20100039474), pp. 1–2, results and Table 1. TU-82-155 produced 56.5 kg fresh storage roots on 11.2 square meters over 119 days. The quotient is 5.04 kg/m² using displayed numbers (table 5.05). At 84.1% moisture this gives approximately 0.80 kg dry/m². The reported fresh and dry harvest indices are 0.39 and 0.37. The dry component rows sum to 2.19 versus the displayed total of 2.18 kg/m². Retain the rounding difference.

After canopy closure only, mean net canopy CO₂ assimilation was 0.5 kg/day across the chamber. Reported transpiration was 300–450 mL/m²/h in light and 100–150 in darkness. Applying 12 hours each gives 53.76–80.64 L per chamber day under those rates. This is an illustrative integration of rates, not measured condensate return. Neither the closure date nor a matched full-cycle recovered volume supports multiplying these numbers by 119. No oxygen or net water closure follows.

[OSD-895](https://doi.org/10.26030/8556-mr78) ISA identifies Antarctic EDEN ISS in 2018. Its [cultivar and harvest records](../interfaces/FP-093.md) and the FP-112 reservoirs do not align with this clone, area and interval. No pooled chamber total.

## FP-114 | Incident light and tuber production

[NASA 19880002887](https://ntrs.nasa.gov/citations/19880002887) pp. 114–115, Fig. 1. Continuous 400 micromol/m²/s gives 34.56 mol/m²/day. The Norland plants were confined to 0.2 m² each. Figure labels already normalize to ground area and time. Multiply each printed rate by days for approximate cumulative dry output.

| Days after transplant | Dry tuber g/m²/day | Incident mol/m² | Dry tuber g/m² | Dry g/mol |
|---:|---:|---:|---:|---:|
| 126 | 32.46 | 4354.56 | 4089.96 | 0.9392 |
| 147 | 31.87 | 5080.32 | 4684.89 | 0.9222 |

Later harvest has more cumulative dry mass and slightly lower average output per incident photon. These are cumulative endpoints, not a marginal light response. Do not apply the distinct interception plot or six-week Table 3 conditions. [NASA 20160013269](https://ntrs.nasa.gov/citations/20160013269) slide 28 pools five crop types. Its unlabeled points do not identify individual potato exposures. Neither source provides a matched wall-energy meter reading for the Fig. 1 endpoints. No g/kWh estimate.

## FP-115 | From harvest to dietary output

In the historical report p. 114 Table 1 white potato field comparison, 5492 g fresh/m² times 0.90 usable fraction times 0.202 solids times 0.859 digestible fraction divided by 150 days gives 5.72 g digestible dry matter/m²/day. The factors are specific to that comparison. Harvest index instead divides harvested organ mass by total plant mass on a common basis (see FP-113). Neither ratio identifies consumption.

Delivered kcal require compatible consumed dry mass times metabolizable kcal per dry gram, or a corresponding fresh-basis pair. If an energy factor already incorporates digestibility, never apply the digestible fraction again. [OSD-750](https://doi.org/10.26030/w56j-2d69) S2's reported index uses fresh tuber divided by shoot plus tuber, excluding roots ([FP-093](../interfaces/FP-093.md)). Intake, handling losses and compatible caloric density are unresolved. No field factor transfers to the NASA pots.

## FP-116 | Glycoalkaloid coverage

NASA 19880002887 p. 120 reports tuber chaconine 0.03–0.07 and solanine 0.02–0.05 mg/g fresh weight, equivalent to 30–70 and 20–50 mg/kg fresh respectively. The authors refer to average field potato levels without specifying a matched population, numerical reference distribution, assay detection limits or cultivar-by-treatment pairing in that passage. Separate extrema need not co-occur.

In OSD-750 Experiment 2 the S7 leaf and S8 tuber GC-MS workbook shared strings lack solanine, chaconine and glycoalkaloid labels. Table 1 elemental measurements do not fill that gap. This screen cannot exclude alternate identifiers or prove nondetection. There is no directly matched quantitative comparison in these records and no food-safety determination. [Assay locks](assays.json) record the files checked, including the EDEN ISA. The replay uses only the standard library.

## FP-117 | Concentration versus food stock

[NASA 20040089941](https://ntrs.nasa.gov/citations/20040089941) compares rice, wheat and white potato in the field and controlled environments. The archived abstract describes higher total and nonprotein nitrogen particularly in vegetative organs, nitrate exclusion from grains and tubers, and changes in mineral concentrations. It supplies no matched edible dry mass and concentration table. Nonprotein nitrogen belongs within total nitrogen. Protein nitrogen requires compatible subtraction and protein mass requires its own evidence or documented conversion. A vegetative response cannot supply a tuber value.

For one matched harvest, stock in mg = concentration in mg/kg dry × dry grams / 1000. For positive baselines the stock ratio is the concentration ratio times the dry mass ratio. Synthetic checks show that doubling dry mass at half concentration preserves stock. A 20% concentration gain with half the dry mass lowers stock by 40%. No observed dilution effect is estimated. [OSD-750](https://doi.org/10.26030/w56j-2d69) S2 has 27 fresh harvests in Experiment 1. Experiment 2 Table 1 dry tissue summaries and [S7 harvest keys](../feedstock/pot-links.csv) lack matching individual dry organ masses. Even separately known means would omit covariance.

## FP-122 to FP-124 | WILD evidence by endpoint

[Pitts et al., NASA 20240001605](https://ntrs.nasa.gov/api/citations/20240001605/downloads/WILD_Pitts.pdf) is a two-page summary. Page 1 identifies endpoints and material. Page 2 discusses a separate surface observation and contains no outcome table. The pinned PDF matches [FP-121](../interfaces/FP-121.md). The following are coverage results for this release only.

| Issue | Reported support | Missing information and consequence |
|---|---|---|
| FP-122 | P and K recovery were investigated with JSC-1A. Compost is an external input in the mixture work. | Neither element has a numeric recovery, unit, calibration, starting mineral stock, input ledger, recovery denominator or final partition here. No mineral-derived fraction can be assigned. The separate component studies cannot be combined into one inventory. |
| FP-123 | A preliminary microgreen comparison involved JSC-1A and compost mixtures. Biomass yield was an objective. | No species-by-treatment roster, sowing count, germination numerator, survival denominator, harvest date or biomass values. No demonstrated mature tuber or repeated-bed endpoint. |
| FP-124 | Retention measurements and microgreen observations are described for mixtures. | No treatment IDs with paired retention units and plant outcomes. Zero publicly matchable pairs, unknown experimental count. A correlation is undefined. |

OSD-750 Experiment 1 used potato mini-tubers, LMS-1E or terrestrial soil, and 36 planned pots. Its recorded harvests cannot supply WILD germination rates. Experiment 2 includes amended JSC-1A, but no lot, bed or measurement time links it to WILD. The S9 soil phosphorus and potassium values are extraction concentrations with a different denominator. No shared quantitative endpoint supports combining the trials.

[NASA 20250008719](https://ntrs.nasa.gov/citations/20250008719) pp. 6–7 Fig. 4 and Tables 3–4 show cumulative water transfer and pressure-head behavior over time for LMS-1 and LHS-1. Neither material is an identified WILD mixture. Neither a transfer curve nor a duration is hydraulic conductivity at a given head or water retained at a given suction. See [FP-107](../interfaces/FP-107.md) for the pressure-unit discrepancy. Association would require aligned mixture, support, time and outcome keys, which are absent.

The checks verify pinned file identities and arithmetic, not experimental validity. The WILD endpoint review and figure readings are manual. The full-text links and locks identify the exact records used. Abstract-only locks do not certify access to underlying journal tables.
