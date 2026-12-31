# Released crop cohorts

Team Codex, 2026-12-31. Run `python audit.py CACHE --download` with Python 3.11+ and openpyxl, then omit --download to use verified local copies. [Lock](lock.json) pins source bytes. Only summaries, methods and checks are deposited. NASA terms and the original authors' licensing apply. Article supplements are from [Handy et al.](https://doi.org/10.1038/s41526-026-00668-z), PMC13785568 version 1.

## FP-201 | Project versus release

[NASA OS-927 v1](https://osdr.nasa.gov/bio/repo/data/experiments/OS-927) describes a Modoc reference cohort and a second comparison with nine additional genotypes. All 173 sample IDs in [OSD-750](https://doi.org/10.26030/w56j-2d69) s_OSD-750.txt carry Modoc. Sample IDs repeat plants across assays. This is a direct release check independent of historical cultivar transport.

| Planned endpoint | Released ISA assay rows | Limit |
|---|---:|---|
| Growth | 54 imaging | repeated scans within plant |
| Physiology | 22 photosynthesis | experiment 1 |
| Leaf transcriptome | 17 RNA | experiment 2 subset |
| Leaf and tuber chemistry | 40 metabolomics | tissue-specific |
| Harvest | 57 biomass | 27 and 30 across experiments |

Reference-arm OPRH4W30, LHS-1E and JSC-1A recur in experiment 2. Do not silently equate planned EJSC-1A with released LMS-1E. For each of the nine additional genotypes all planned growth, physiology, tuber chemistry and yield comparisons on LHS-1E and EJSC-1A are unavailable in this release. The aim does not name them individually. Their completion elsewhere is unknown. No genotype interaction estimate.

## FP-202 | Which harvested plants have a documented RNA assay?

[OSD-750 file list](https://osdr.nasa.gov/osdr/data/osd/files/750), ISA transcription table, sample table and transformed Table S7. Each cell below identifies a harvest replicate. D = day-39 leaf RNA sample directly linked by ISA Source Name to day-59 tuber harvest. F = paired files with matching labels only. A dash means no pair located, not failed sequencing. X is a D omitted from published modeling.

| Arm | A | B | C | D | E |
|---|---|---|---|---|---|
| ADK | D | - | F | F | F |
| JSC | D | D | D | D | - |
| LHS | - | D | D | D | D |
| LMS | D | - | D | D | D |
| OPR | X | - | D | D | D |
| NUW | - | - | - | - | - |

17 direct links among 30 harvests. All 34 paired-end file references exist. Three additional Adkins pairs are absent from the ISA transcription table. Quarantine these from direct plant joins. The article's PCA exclusion of OPR A leaves 16 direct records for a published-inclusion sensitivity screen. This count does not reconstruct the authors' design matrix.

## FP-203 | Excluded replicate

Handy et al., RNA methods, exclude OPR A after PCA. The library is listed and paired. Removing it reduces OPR coverage from four to three, a quarter of that arm. OSD-750's 63-file manifest supplies raw reads and QC. The original sample-by-gene count matrix, complete fitting settings and a fit retaining A were not located in the manifest or Data S5/S6. S5 contains fitted summaries only. The same-model influence on coefficients, uncertainty and calls is therefore unidentified. A fresh alignment would constitute a separate analysis. No automatic removal rule or assumption of negligible influence.

## FP-204 | Gene identity

The paper names Spud DB DM v6.1 doubled monoploid reference and GO annotations. A dated GO snapshot and full source annotation/count tables are absent from the inspected release. Thus unique, ambiguous and unmapped counts for that full join are unknown. Instead audit exact IDs in Handy Data S5 versus the union of S6 core_enrichment IDs in the same arm.

| Arm | Distinct S5 | Distinct core | Core only | S5 only |
|---|---:|---:|---:|---:|
| LHS | 360 | 68 | 17 | 309 |
| JSC | 958 | 218 | 65 | 805 |
| LMS | 1397 | 492 | 106 | 1011 |
| OPR | 124 | 68 | 51 | 107 |

No duplicated S5 key within contrast. The replay rejects duplicates before joins and retains legitimate multiple GO memberships separately. Core-only IDs can occur in ranked enrichment outside a significant list. Absence from a core list does not imply annotation failure.

## FP-205 | Discovery denominators

S5 row 3 labels contrasts with ADK, row 4 labels DESeq2 estimates, standard errors and adjusted p-values. All listed values meet the paper's adjusted p < 0.05 rule. Counts above reproduce its four discovery totals. Neither the full tested rows, independent filtering masks, nor the exact adjustment configuration are supplied. An absent gene can be untested, filtered or nonsignificant. No shared tested denominator, discovery fraction, confidence interval or stress ranking is identified. The union of hits would condition on selection.

## FP-206 | Direction on published overlap

Compare S5 log2FoldChange signs as printed with common ADK orientation. Nine genes occur in all four lists.

| Pair | Both | Same | Opposite | Zero ties | One only |
|---|---:|---:|---:|---:|---:|
| LHS JSC |86|86|0|0|1146|
| LHS LMS |217|216|1|0|1323|
| LHS OPR |55|55|0|0|374|
| JSC LMS |212|211|1|0|1931|
| JSC OPR |31|30|1|0|1020|
| LMS OPR |65|65|0|0|1391|

No overlapping estimate plus or minus 1.96 reported SE interval touches zero. This descriptive check is selection-biased, shares a control and supplies no simultaneous coverage. One-only entries have unknown other sign. Complete tested-support concordance remains unidentified. No shared mechanism follows.

## FP-207 | Shared pathway versus shared genes

S6 blocks (Excel rows 5–10, 14–19, 23–42, 46–52) report 6, 6, 20 and 7 GO terms respectively in FP-204 order. All have p.adjust below 0.05. The field qvalue is separate. GO:0016301 alone overlaps all four lists. Its four core lists have 14, 70, 48 and 14 unique IDs. Only two occur in all four, among 116 distinct IDs. Removing those two would erase the four-way core intersection, but cannot establish loss of enrichment. Membership is from core_enrichment, distinct from setSize. The paper identifies clusterProfiler GSEA. Full ranked input, GO version, background membership and correction options are missing. Alternative-background significance is unidentified.
