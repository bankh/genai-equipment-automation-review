# PRISMA Query Log — Database Search

Databases: Scopus (TITLE-ABS-KEY), Web of Science (TS=, starter API), IEEE Xplore (metadata).
Window: 2019–2026 (PUBYEAR > 2018 AND PUBYEAR < 2027). Retrieval date: 2026-07-16.
Recall benchmark: the review's 61 known-relevant empirical studies at the time
of query calibration (frozen in `benchmark/recall_benchmark_61.csv`); peer-reviewed subset n=48
(13 arXiv-only preprints are not DB-indexed and are expected misses).

## v0 — baseline

Initial term families.

| DB | Count | Retrieved |
|---|---|---|
| Scopus | 2,610 | data/scopus_v0 |
| WoS | 603 | data/wos_v0 |
| IEEE | 670 | data/ieee_v0 |
| **Pooled (dedup)** | **3,134** | data/pool_v0 |

Recall: 22/48 peer-reviewed = **46%**. Diagnosis: equipment family too narrow
(no robot-programming/HRC phrases, no generic industrial-automation phrases,
no maintenance/diagnosis task terms, no AFM/CD-SEM).

## v1 — equipment-family expansion

Added: "robot* programming", "robotic assembly", "human-robot collaboration",
"machine tending", "atomic force microscop*", "CD-SEM", "industrial automation",
"smart manufacturing", "intelligent manufacturing", "smart factory", "shopfloor",
"shop floor", "industrial process control", "predictive maintenance",
"industrial fault diagnosis".

| DB | Count | Retrieved |
|---|---|---|
| Scopus | 5,333 | data/scopus_v1 |
| WoS | 1,613 | data/wos_v1 |
| IEEE | 2,752 | data/ieee_v1 |
| **Pooled (dedup)** | **7,356** (2,342 dupes; 1,984 in ≥2 DBs) | data/pool_v1 |

Recall: 41/48 peer-reviewed = **85%**. Remaining 7 misses:

| Study | Cause | Disposition |
|---|---|---|
| gu2024anomalygpt | term gap: "industrial anomal*" | → v2 |
| zang2025sage | term gap: "industrial anomal*" | → v2 |
| boskabadi2025industrial | no equipment-family term in title/abs (chem-eng perspective) | Design-OS search |
| liang2023code | foundational robotics (ICRA), no manufacturing terms | Design-OS search |
| xia2024applying | venue not indexed (atp magazin) | Design-OS search |
| tarapder2026edge | venue not indexed (10.63125 publisher) | Design-OS search |
| ravichandran2026safety | no stable DOI / not indexed at retrieval date | Design-OS search |

Note: bare "anomaly detection" was probed and rejected (+2,231 Scopus records
for ≤3 target studies; overwhelmingly non-equipment CV literature).

## v2 — registered query

v1 + "industrial anomal*" in the equipment/task family.

| DB | Count | Retrieved |
|---|---|---|
| Scopus | 5,424 | data/scopus_v2 |
| WoS | 1,671 | data/wos_v2 |
| IEEE | 2,785 | data/ieee_v2 |
| **Pooled (dedup)** | **7,456** (2,424 dupes; 2,052 in ≥2 DBs) | data/pool_v2 |

Recall: 43/48 peer-reviewed = **90%** (gu2024anomalygpt and zang2025sage
recovered as intended). The 5 remaining misses are the documented
cases above that enter through the Design-OS search (2 non-indexed venues, 1 not-yet-indexed/no-DOI,
1 foundational robotics outside manufacturing terms, 1 perspective article
without equipment-family terms). **v2 is the registered query.**

Non-retrieved known studies (arXiv preprints + the 5 Design-OS search rows above)
enter the PRISMA flow as **identification via other methods** (question-driven
searches of the Design-OS literature phase), following the two identification routes of PRISMA 2020.
