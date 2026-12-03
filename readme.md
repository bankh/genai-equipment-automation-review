<div align="center">

<h1>Generative and Agentic AI for Manufacturing Equipment and Automation</h1>
<p><strong>A Taxonomy-Driven Hybrid Systematic Review — companion repository</strong></p>

[![Paper: ASME MSEC 2027](https://img.shields.io/badge/Paper-ASME%20MSEC%202027-blue.svg)](https://event.asme.org/MSEC)
[![Status: under review](https://img.shields.io/badge/Status-under%20review-orange.svg)](#citation)
[![License: Educational Use Only](https://img.shields.io/badge/License-Educational%20Use%20Only-lightgrey.svg)](license.md)

[Overview](#overview) | [Repository Structure](#repository-structure) | [Two Searches](#two-searches) | [Where Each Paper Artifact Lives](#where-each-paper-artifact-lives) | [Reproducing the Database Search](#reproducing-the-database-search) | [Not Redistributed](#not-redistributed) | [Citation](#citation) | [License](#license)

</div>

---

This repository accompanies the paper:

> **Generative and Agentic AI for Manufacturing Equipment and Automation: A Taxonomy-Driven Hybrid Systematic Review**
> Sinan Bank, Bircan Bugdayci, Vinh Nguyen
> *ASME Manufacturing Science and Engineering Conference (MSEC) 2027*, co-located with NAMRC 55, Symposium on Machine Tools, Industrial Robots, and Controllers: Programming, Control, and Autonomous Operation with Generative and Agentic AI (under review)
>
> **Corresponding author:** Sinan Bank ([sinan.bank@colostate.edu](mailto:sinan.bank@colostate.edu)), Department of Systems Engineering, Colorado State University

## Overview

Generative AI models and agentic architectures are beginning to change how
manufacturing equipment is programmed, operated, and maintained, yet the
evidence is scattered across robotics, software, and manufacturing venues.
The review organizes that evidence through a three-axis taxonomy (AI
capability, equipment class, automation lifecycle stage) and rates 55
studies and methods on a conservative five-level maturity ladder
cross-walked to technology readiness levels. Two searches feed
the review. An author-audited Design-OS corpus, built from twelve
natural-language research questions with AI-assisted discovery, provides
the primary reference base. A PRISMA-informed scripted database search over
Scopus, Web of Science, and IEEE Xplore supplements it and is used to check
where evidence is present and where it is absent.

This repository releases everything the paper says it releases: the search
prompts, the Design-OS specification, the SLR-grade search log, the verified
reference corpus, the evidence workbook, the maturity assignment table, and the PRISMA analysis code
with its results.

<div align="center">
  <img src="./RepoAssets/review_workflow.png" width="55%"/>
  <p><strong>Figure.</strong> Review methodology. Small caps are PRISMA 2020 phases; gray italics are the Design-OS stages released in <code>design-os/</code>.</p>
</div>

## Repository Structure

```
genai-equipment-automation-review/
├── readme.md                       This file
├── license.md                      Terms of use
├── RepoAssets/                     Figures used in the readme files
├── design-os/                      Design-OS search (primary corpus)             → design-os/readme.md
│   ├── lit/
│   │   ├── search-log.md           One row per search run (engine, date, question, filters, hits, screened in)
│   │   ├── scholar-prompts.md      Q0–Q6 landscape questions and returned hits
│   │   ├── scholar-prompts-focused.md   QF1–QF5 gap-driven questions and returned hits
│   │   ├── deep-research-prompts.md          Single-report deep-research prompt (landscape)
│   │   ├── deep-research-prompts-focused.md  Single-report deep-research prompt (gap-filling)
│   │   ├── references.bib          Verified corpus with per-entry verification tags
│   │   └── evidence_workbook.xlsx  Claim-to-source record: verbatim passages, page locators, interpretations (.csv copy alongside)
│   └── specs/2026-07-15-genai-equipment-automation-review/
│       ├── spec.md                 Literature search specification (scope, questions, criteria, verification and classification rules)
│       └── visuals/table1-data.md  Taxonomy × maturity assignments behind the heatmap and Appendix B
└── prisma-slr/                     Database search (supplementary)               → prisma-slr/readme.md
    ├── queries/                    Registered Boolean queries v0–v2 per database
    ├── benchmark/                  Frozen 61-study recall benchmark (query calibration, 2026-07-16)
    ├── scripts/                    Database search, de-duplication, pre-filter, recall check
    ├── data/pool_v0..v2/           De-duplicated pools and count reports
    ├── data/screening_v2/          Screening and classification decisions, count reports,
    │                               human_audit.xlsx (author audit), datasets_and_repos_from_human_audit.*
    ├── query_log.md                Query registry and recall calibration
    ├── screening_criteria.md       Inclusion/exclusion criteria applied by the LLM screen
    ├── screening_criteria_v3.md    Rule set applied by the author audit (exclusion codes X1–X6)
    ├── screening_report.md         Screening results and screener-validity measurement
    └── .env.example                API credential template
```

## Two Searches

| | Design-OS search (`design-os/`) | Database search (`prisma-slr/`) |
|---|---|---|
| Role in the paper | Primary reference corpus; the synthesis and maturity map draw on it | Supplementary check of coverage and gaps; candidate layer only |
| Identification | 12 natural-language questions in a semantic search engine, plus AI-assisted discovery | Registered Boolean query (v2) run against Scopus, Web of Science, IEEE Xplore |
| Date | 2026-07-15 | 2026-07-16 |
| Screening | Author screening against written criteria; every reference verified against its primary document | Deterministic pre-filter, LLM-assisted title/abstract screening with measured sensitivity, taxonomy classification, author audit |
| Output | `references.bib` (verified corpus), `table1-data.md` (maturity assignments) | `pool_v2/pool.csv`, `screening_v2/decisions.csv`, `classification_audit.csv` |

## Where Each Paper Artifact Lives

| Paper location | Artifact | File |
|---|---|---|
| Sec. 2, Appendix A | Search prompts (12 questions) | `design-os/lit/scholar-prompts.md`, `scholar-prompts-focused.md` |
| Sec. 2, Appendix A | Deep-research prompts | `design-os/lit/deep-research-prompts*.md` |
| Appendix A | Complete search log | `design-os/lit/search-log.md` |
| Sec. 2 | Design-OS specification (literature search) | `design-os/specs/.../spec.md` |
| Reference list | Verified corpus with verification tags | `design-os/lit/references.bib` |
| Sec. 2 | Evidence workbook (332 verbatim passages from 93 sources, with page locators, source versions, and interpretations) | `design-os/lit/evidence_workbook.xlsx`, `.csv` |
| Fig. (heatmap), Appendix B | Maturity assignment table | `design-os/specs/.../visuals/table1-data.md` |
| Appendix A | Boolean query versions and per-database counts | `prisma-slr/queries/`, `prisma-slr/query_log.md` |
| Appendix A | Screening protocol and reason codes | `prisma-slr/screening_criteria.md`, `screening_criteria_v3.md`, `screening_report.md` |
| PRISMA flow figure | Stage counts | `prisma-slr/data/pool_v2/pool_report.json`, `screening_v2/*_report.json` |
| Sec. 2, PRISMA flow figure | Author audit of 1,378 records (703 retained, 675 excluded with codes) | `prisma-slr/data/screening_v2/human_audit.xlsx` |
| Appendix C | Datasets, repositories, and videos named in the candidate pool | `prisma-slr/data/screening_v2/datasets_and_repos_from_human_audit.*` |

## Reproducing the Database Search

The database search is fully re-runnable with your own API keys. Setup, the
pipeline steps, and the headline counts are documented in
[`prisma-slr/readme.md`](prisma-slr/readme.md). The recall check
(`scripts/recall_check.py`) reports two figures and keeps them apart: recall
against the frozen 61-study benchmark used to calibrate the query (90%, the
figure in the paper), and recall against the released 55-study corpus (93%).
It runs from a clean clone without extra inputs.

## Not Redistributed

- Raw Scopus, Web of Science, and IEEE Xplore exports and abstract texts,
  in line with the databases' terms of use. Every shared record carries a
  DOI or database identifier.
- Reference PDFs. Every entry in `references.bib` carries a DOI, arXiv ID,
  or URL.
- Working notes of the literature search and the raw deep-research reports.
  See [`design-os/readme.md`](design-os/readme.md) for what was left out and why.

## Citation

```bibtex
@inproceedings{bank2027genai,
  author    = {Bank, Sinan and Bugdayci, Bircan and Nguyen, Vinh},
  title     = {Generative and Agentic {AI} for Manufacturing Equipment and Automation: A Taxonomy-Driven Hybrid Systematic Review},
  booktitle = {Proceedings of the ASME 2027 22nd International Manufacturing Science and Engineering Conference (MSEC2027)},
  year      = {2027},
  note      = {under review}
}
```

The review methodology builds on Design-OS:

```bibtex
@inproceedings{Bank2026DesignOS,
  author    = {Bank, H. Sinan and Herber, Daniel R. and Bradley, Thomas H.},
  title     = {Design-{OS}: A Specification-Driven Framework for Engineering System Design with a Control-Systems Design Case},
  booktitle = {Proceedings of the ASME 2026 IDETC/CIE},
  year      = {2026}
}
```

## License

Copyright (c) 2026–2027 Sinan Bank. All rights reserved.

The contents of this repository are provided for **educational purposes
only**, which are teaching, study, and non-commercial academic research.
Results, figures, and short excerpts derived from them may be published in
academic work that cites the paper. No commercial use, redistribution, or
distribution of modified versions is permitted without prior written consent
from the copyright holder, apart from what GitHub's Terms of Service grant to
users of a public repository. Database-derived records remain subject to the
terms of use of Scopus, Web of Science, and IEEE Xplore. The contents are
provided "as is", without warranty of any kind, and may contain errors. The
full terms are in [license.md](license.md).
