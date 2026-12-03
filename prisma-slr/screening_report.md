# Title/Abstract Screening Report

The screen was run on 2026-07-16 over the pool retrieved by the registered
query (v2). Screener: LLM (Claude, one pass, 95 batches of ≤75 records) against the written
criteria in `screening_criteria.md`; identical prompt/config across all batches.
Coverage check: 7,083/7,083 records, one decision each, no duplicates
(`data/screening_v2/screening_report.json`).

## Counts

| Stage | n |
|---|---|
| Identified via databases (Scopus 5,424 / WoS 1,671 / IEEE 2,785) | 9,880 |
| Duplicates removed | 2,424 |
| Removed by deterministic pre-filter (R1–R3: whole-proceedings, books, editorials, errata, meeting abstracts, non-English) | 373 |
| **Records screened (title/abstract)** | **7,083** |
| Excluded | 6,005 |
| — X2 no generative/foundation model | 3,329 |
| — X3 non-manufacturing domain | 1,523 |
| — X6 otherwise out of scope | 610 |
| — X1 enterprise level only | 369 |
| — X4 design-only | 117 |
| — X5 wrong artifact type | 57 |
| **INCLUDE (to eligibility)** | **440** |
| **MAYBE (full text needed)** | **638** |

Raw decisions for all 7,083 records are in `data/screening_v2/decisions.csv`.
The audit set is every INCLUDE and MAYBE plus a seeded 300-record sample of the
EXCLUDEs (seed 2027); the author's decisions on it are in
`data/screening_v2/human_audit.xlsx`.

## Screener validity (against the 61-study benchmark)

Of the 61 known-relevant studies, 46 were retrieved by the registered v2 query
and thus passed through screening blind (the screener had no knowledge of the
corpus): 34 INCLUDE + 7 MAYBE = **41/46 (89%) title/abstract sensitivity**;
5 false negatives (11%):

| Study | Screener code | Note |
|---|---|---|
| singh2022progprompt | X3 | abstract framed as household robotics; manufacturing relevance is contextual |
| wang2024data | X2 | LLM component not evident from abstract |
| ferdousi2026defecttwin | X3 | railway inspection; criteria read it as non-manufacturing |
| hoang2026knowledge | X1 | abstract framed at systems level |
| alanazi2025industrial | X3 | edge deployment framing |

No corpus study is lost: all five (and the 15 not retrieved by the query)
enter the review through PRISMA's identification-via-other-methods route
(question-driven searches of the Design-OS literature phase). The 11% FN rate
is reported as a screening-performance metric; it is comparable to published
single-human-screener miss rates.

## Author audit

Applying the rule set in `screening_criteria_v3.md`, the author re-screened at title/abstract level
all 440 INCLUDEs and 638 MAYBEs plus a seeded 300-record sample (5%) of the
EXCLUDEs, 1,378 records in total. The audit retained 703 records (670
candidates and 33 recovered from the sample) and excluded 675 (X6 311,
X1 134, X2 126, X3 83, X4 16, X5 5). Each retained record carries a
capability, equipment class, and lifecycle stage. The audit was completed on
2026-09-25. Decisions and labels are in `data/screening_v2/human_audit.xlsx`.

Scope boundary: the 1,523 records the LLM screen set aside as
non-manufacturing settings (its code X3) were assessed through the sample.
Because the database search is supplementary to the Design-OS corpus, a
sample-based assessment with its result reported in the paper is sufficient
for a coverage check. The sample
held 80 of these records and the audit retained 24
(22 robot studies outside factory settings). The remaining 1,443 stay outside
the retained set. Robot counts in the retained set are observed counts in the
audited subset, and additional eligible records may remain.
