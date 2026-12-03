# PRISMA Database Search — GenAI for Manufacturing Equipment Automation

Reproduction package for the scripted database search of the
hybrid systematic review *"Generative and Agentic AI for Manufacturing
Equipment and Automation: A Taxonomy-Driven Hybrid Systematic Review"*
(ASME MSEC 2027). The review follows PRISMA 2020 with two identification
searches; this folder covers the database search end to end: registered Boolean
queries, database harvesting, de-duplication, recall validation, screening,
and taxonomy classification.

## Contents

```
queries/            Registered Boolean queries, versions v0-v2, per database
benchmark/          Frozen 61-study recall benchmark used for query calibration
scripts/            Search, de-duplication, pre-filter, and recall scripts (Python 3.10+; `requests` for the database pulls)
data/pool_v0..v2/   De-duplicated pools and per-version count reports
data/screening_v2/  Screening + classification decisions, count reports, author audit
query_log.md        Query registry: versions, counts, recall calibration
screening_criteria.md  Written inclusion/exclusion criteria (v2) applied by the archived LLM screen
screening_criteria_v3.md  Rule set applied by the author audit; exclusion codes X1-X6
screening_report.md    Screening results and screener-validity measurement
.env.example        API credential template
```

Raw database exports (full Scopus/WoS/IEEE record dumps) and abstract texts
are **not redistributed** here, in line with the databases' terms of use.
Every script needed to regenerate them with your own API keys is included,
and every shared record carries its DOI or database identifier so
individual records can be verified directly.

## Setup

1. Python 3.10+; `pip install requests` (used by the three database search scripts).
2. Copy `.env.example` to `.env` and fill in your keys:
   - Scopus (Elsevier developer portal; institutional token where applicable)
   - Web of Science Starter API (Clarivate developer portal)
   - IEEE Xplore Metadata API
3. Run everything from this directory.

## Pipeline

Retrieval window 2019–2026; original retrieval date 2026-07-16. The
registered query is version **v2** (see `query_log.md` for the v0→v2
calibration against a 61-study known-relevant benchmark: 46% → 85% → 90%
peer-reviewed recall). That benchmark is frozen in
`benchmark/recall_benchmark_61.csv` as it stood on 2026-07-16.
`scripts/recall_check.py` reports recall against it (43/48 = 90%) and,
separately, against the released 55-study corpus (39/42 = 93%).

```bash
# 1. Probe counts, then pull each database (writes CSV + JSON per database)
python3 scripts/scopus_search.py  --query-file queries/scopus_v2.txt --count-only
python3 scripts/scopus_search.py  --query-file queries/scopus_v2.txt --out-dir data/scopus_v2
python3 scripts/wos_search.py     --query-file queries/wos_v2.txt    --out-dir data/wos_v2
python3 scripts/xplore_search.py  --query-file queries/ieee_v2.txt   --out-dir data/ieee_v2

# 2. Merge and de-duplicate (DOI exact, then fuzzy title >=0.92 with year +-1)
python3 scripts/dedupe_pool.py v2        # -> data/pool_v2/pool.csv + pool_report.json

# 3. Recall validation against the frozen 61-study benchmark
#    (benchmark/recall_benchmark_61.csv) and the released 55-study corpus
python3 scripts/recall_check.py v2 --benchmark both

# 4. Abstract backfill for screening (Semantic Scholar batch API, then OpenAlex)
python3 scripts/fetch_abstracts.py v2
python3 scripts/fetch_abstracts_openalex.py v2

# 5. Deterministic pre-filter (document types, retractions, non-English)
python3 scripts/prefilter.py v2          # -> data/screening_v2/to_screen.csv

# 6. Title/abstract screening (LLM-assisted, criteria in screening_criteria.md)
#    Decisions are produced in batches of <=75 records against the written
#    criteria, with the same prompt for every batch. See screening_report.md
#    for the measured 89% blind sensitivity and the audit protocol. The
#    decisions and stage counts are in data/screening_v2/decisions.csv
#    (with the batch number of each record) and screening_report.json.

# 7. Taxonomy classification of screen-positive records (LLM-assisted, on
#    the review taxonomy). The labels with the classifier's reasoning and
#    the counts are in data/screening_v2/classification_audit.csv and
#    classification_report.json.

# 8. Author audit (title/abstract level, completed 2026-09-25). The author
#    re-screened all 1,078 screen-positive records plus a seeded 300-record
#    (5%) sample of the LLM exclusions, 1,378 in total, and assigned each
#    retained record a capability, equipment class, and lifecycle stage.
#    Records the LLM screen set aside as non-manufacturing settings (1,523)
#    were assessed through that sample: it held 80 of them and the audit
#    retained 24. The other 1,443 stay outside the retained set.
#    Decisions, exclusion codes, and MODEL-vs-HUMAN comparison columns are in
#    data/screening_v2/human_audit.xlsx (Audit sheet; abstract column removed).
```

## Headline numbers (retrieval 2026-07-16, query v2)

| Stage | n |
|---|---|
| Identified (Scopus 5,424 / WoS 1,671 / IEEE 2,785) | 9,880 |
| After de-duplication | 7,456 |
| Removed by pre-filter | 373 |
| Screened at title/abstract | 7,083 |
| Excluded (six reason codes) | 6,005 |
| Screen-positive, classified on the review taxonomy (440 include, 638 maybe) | 1,078 |
| Author-audited (1,078 candidates + 300-record exclusion sample) | 1,378 |
| Retained after author audit (670 candidates + 33 recovered from the sample) | 703 |
| Excluded at author audit (X6 311, X1 134, X2 126, X3 83, X4 16, X5 5) | 675 |
| Set aside by the LLM screen as non-manufacturing settings; assessed by sample (80 sampled, 24 retained) | 1,523 |

Screening decisions and per-record classification labels with reasoning
are in `data/screening_v2/`. The author audit
workbook `human_audit.xlsx` carries one row per audited record with the
MODEL and HUMAN decision, exclusion code, capability, equipment, and
lifecycle side by side; the abstract column is blank in the released copy. The de-duplicated
pool (`data/pool_v2/pool.csv`) lists title, DOI, venue, year, and source
database(s) per record.

## Notes

- API quotas: Scopus and WoS enforce weekly/daily quotas; the pull scripts
  page politely and can be re-run per database.
- `10.3969/...` DOIs (Chinese registry) may not resolve at doi.org; use the
  database record link instead.
- The Design-OS search of the review (question-driven searches) and the
  curated corpus are in [`../design-os/`](../design-os/readme.md); this folder
  covers the database search.
