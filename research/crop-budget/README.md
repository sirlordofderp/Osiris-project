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
