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
