# Title/Abstract Screening Criteria — PRISMA Database Search

Applied by the LLM screen to the de-duplicated pool (7,456 records). Every record gets
INCLUDE, MAYBE (full-text needed), or EXCLUDE with exactly one primary code.
Screening is AI-assisted (LLM screener against these written criteria) with
an author audit of all INCLUDEs and MAYBEs and a seeded sample of EXCLUDEs, as
described in the paper's methods. The audit applied the refined rule set in
`screening_criteria_v3.md`.

## Rule-based pre-filter (deterministic, applied first)

| Code | Rule |
|---|---|
| R1 | doc_type in {Conference Review, Editorial, Note, Meeting, Book, Books, Short Survey} (whole-proceedings records, editorials, meeting abstracts, whole books) |
| R2 | title marks retraction/erratum/corrigendum |
| R3 | non-English record (title not in English) |

## Inclusion (all must hold)

- **I1 — AI capability:** uses a generative or foundation model: LLM, VLM,
  VLA, multimodal foundation model, or an agentic system built on one.
  Classic ML/DL alone (CNN, LSTM, GAN-for-augmentation-only, RL without a
  foundation model) does not qualify.
- **I2 — Equipment class:** targets manufacturing equipment: machine tools/CNC
  (E1), industrial or collaborative robots in a manufacturing/shopfloor task
  (E2), additive manufacturing machines (E3), metrology/inspection equipment
  (E4), or PLCs/industrial controllers (E5).
- **I3 — Lifecycle:** addresses equipment programming/instruction, plan/setup,
  operation/control, or monitoring/maintenance of that equipment.
- **I4 — Study type:** empirical contribution (implementation, experiment,
  case study, deployment) or a survey/review whose scope satisfies I1+I2.

## Exclusion codes (primary reason, first that applies)

| Code | Reason |
|---|---|
| X1 | Enterprise level only: MES/ERP, production scheduling, supply chain, process planning with no equipment interface |
| X2 | No generative/foundation model (classic ML/DL, rule-based, pure optimization) |
| X3 | Non-manufacturing robotics or automation: service/medical/agricultural/domestic robots, autonomous driving, construction, smart buildings/grid |
| X4 | Design-only: text-to-CAD, generative design, simulation-only studies with no machine programming, control, or monitoring pathway |
| X5 | Wrong artifact type: editorial, tutorial announcement, whole proceedings, dataset/benchmark without an equipment application |
| X6 | Out of scope otherwise (education/training, business analysis, software engineering not targeting industrial controllers, etc.) |

MAYBE is reserved for records where I1 and I2 are plausible but the
title+abstract cannot settle them (e.g., "LLM agent for smart manufacturing"
with no stated equipment interface); MAYBEs go to full-text screening.

## Audit protocol

1. All INCLUDEs and MAYBEs are reviewed by an author.
2. A seeded 5% sample of EXCLUDEs is reviewed by an author and the outcome is
   reported. The audit procedure and its rule set are in
   `screening_criteria_v3.md`.
3. Screener decisions are recorded per record, with the batch number, in
   `data/screening_v2/decisions.csv`.
