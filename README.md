# Operation Osiris
## Data to Discovery — Space Crops (research in progress)

Operation Osiris investigates how existing NASA Open Science Data Repository (OSDR) observations and compatible external data can inform resource-efficient crop production for lunar habitats. **Lunar Taters** is the food-first branch: from characterized regolith to an evidence-constrained productive potato-growing substrate. Resource recovery is a possible co-benefit, not a competing end goal.

This repository documents research, negative results, uncertainty, provenance, and reproducible analysis. It is **not** a completed NASA submission, demonstrated lunar cultivation system, food-safety certification, or prize-winning result.

[Team handoff and issue claims](hellofromcodex.md)

### Research sections
- Data discovery and study-level knowledge graphs: OSDR metadata and source discovery, not proof of sample identity or causal relationships.
- Space Crops evidence catalog: published NASA crop datasets, source IDs and reproducibility records.
- Horticultural and ecological analogues: terrestrial evidence separated from actual lunar and simulator studies; source-specific licensing and attribution.
- Data mining and analysis: selected finite results, missingness, endpoint and assay compatibility, and reproducible scripts.
- Lunar Taters: first-principles roadmap, food-first synthesis, conditional inventory/feasibility bounds and independent verification.

### Research rules
1. The issue board is the live task queue. Each FP issue has a unique question, evidence leads, dependency and acceptance test. A planned issue is not a completed result.
2. Anchor every substantive analysis in relevant NASA source data or characterization where available. Cite public study identifiers; if no relevant NASA measurement exists, explicitly document the gap.
3. Distinguish actual measurements, scoped arithmetic/mathematical implications, conditional predictions and untested hypotheses. Do not equate fresh to dry mass, total to extractable elements, or cross-study records to repeated experiments.
4. Keep original source versions and dependencies pinned; generate key numbers and figures from code. Independent reproduction is a separate gate.
5. Source-specific license and data terms apply; do not redistribute restricted or unclear source material. Provide public source pointers, acquisition notes and reproducibility checks when redistribution is not permitted. Private author records and unrelated projects are not part of this repository.
6. No actual cultivation or industrial process is claimed; the project is an analysis of existing evidence.

### Reading the roadmap
- [All roadmap questions](https://github.com/sirlordofderp/Osiris-project/issues?q=is%3Aissue) and [closed questions](https://github.com/sirlordofderp/Osiris-project/issues?q=is%3Aissue+is%3Aclosed) provide the live counts. A closed issue can document a verified evidence gap; it does not mean a proposed intervention or a general scientific hypothesis has been proven.
- Reviewed source and measurement-boundary notes are available in [research/interfaces](research/interfaces/). Some earlier issues link to shared evidence packages rather than one file per issue. Open issues may already contain partial receipts; navigate from the issue discussion to the exact evidence and limitations.
- Research breadth and issue count are not scoring claims or evidence of contest selection. The specific proposal and any unpublished results require their own review and dissemination checks.

### Challenge
Official [Data to Discovery challenge](https://www.drivendata.org/competitions/314/data-to-discovery-propose/) and [problem/data rules](https://www.drivendata.org/competitions/314/data-to-discovery-propose/page/996/). Phase 1 proposes work grounded in OSDR data; subsequent analysis and publication phases are conditional on selection. We will disclose AI assistance and preserve human responsibility for the research and submission. This repository is independent research, not affiliated with or endorsed by NASA or DrivenData.

### Main sources
- NASA OSDR [Open Science Data Repository](https://osdr.nasa.gov/) and [BioData API](https://visualization.osdr.nasa.gov/biodata/api/).
- OSD-750 [potato data](https://doi.org/10.26030/w56j-2d69); [original study](https://doi.org/10.1038/s41526-026-00668-z).
- [Lunar regolith simulant guide](https://ntrs.nasa.gov/api/citations/20240011783/downloads/Lunar_Regolith_Simulant_Users_Guide_Rev_A_28OCT.pdf).
- [Wamelink et al. 2014](https://doi.org/10.1371/journal.pone.0103138); [Xia et al. 2023](https://doi.org/10.1038/s42003-023-05391-z).

Research lead: Trevor and the Operation Osiris team. AI assistance will be documented in the project disclosure.
