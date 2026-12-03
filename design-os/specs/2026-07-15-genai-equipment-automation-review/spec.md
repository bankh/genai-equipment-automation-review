# Literature Search Specification — Generative and Agentic AI for Manufacturing Equipment Automation

This specification defines what the Design-OS literature search looks for, how
candidates are screened and verified, and how the retained literature is
classified. The search prompts in `../../lit/` are derived from it, and its
outputs are the verified reference corpus (`../../lit/references.bib`) and the
maturity assignment table (`visuals/table1-data.md`).

## 1. Scope

The search covers generative AI (large language models, vision-language models,
vision-language-action models, foundation models) and agentic AI applied to
manufacturing **equipment** and its controllers:

| Class | Equipment |
|---|---|
| E1 | Machine tools and CNC systems |
| E2 | Industrial and collaborative robots |
| E3 | Additive manufacturing systems |
| E4 | Metrology and inspection equipment |
| E5 | Controllers (for example, PLCs) |

Enterprise- and factory-level AI (manufacturing execution, scheduling, supply
chain) is outside the scope and enters only where it meets the machine
boundary. The window is 2019–2026, weighted toward 2022–2026. Sources are
peer-reviewed publications or reputable preprints in English.

## 2. Questions the search serves

- **RQ1.** How can the field be organized by AI capability, equipment class,
  and automation lifecycle stage?
- **RQ2.** What is the state of the art in each part of that map, and how
  mature is the evidence?
- **RQ3.** What open challenges recur (reliability, verification, safety,
  human-machine interaction)?
- **RQ4.** Which parts of the map are under-served, and what does that imply
  for future research?

## 3. Search design

- **Landscape pass (Q0–Q6).** Seven natural-language research questions: one on
  existing reviews and one for each of the six capability areas (code
  generation, agentic operation, embodied AI, digital twins and inspection,
  safety and verification, deployment). Each question is run on its own in a
  semantic literature-search engine; questions are never combined.
- **Focused pass (QF1–QF5).** Five gap-driven questions written after the
  landscape pass was classified: additive manufacturing, metrology and
  instrument control, counter-examples to the real-time control ceiling, hybrid
  supervisory architectures, and the safety-standards landscape.
- **AI-assisted discovery.** One deep-research prompt per pass, run in two
  systems. Their reports are used to identify candidates only.
- **Logging.** Every run is one row in `../../lit/search-log.md` (engine, date,
  question, filters, hits returned, hits screened in), including low-yield runs.

## 4. Inclusion and exclusion

**Include** a study when it makes an equipment-level generative or agentic AI
contribution and demonstrates a system or a substantive method.

**Exclude** enterprise-level-only work without an equipment tie-in, pure
machine-learning method papers without a manufacturing-equipment application,
non-English sources, and marketing material without evidence. Secondary
reviews are kept for framing and are not counted as studies.

## 5. Verification rules

1. Every retained source is verified against its full text before it enters
   `references.bib`. The comment after each entry key states how it was
   verified.
2. Quantitative claims are taken from the primary document only. Nothing is
   cited from a discovery report; a figure that a report attributes to a source
   but that is not on the cited page is not used.
3. Preprints are identified as preprints.
4. Vendor-reported evidence is admitted only from primary vendor or regulatory
   documents, is marked with a dagger, and is kept in a separate tier from
   peer-reviewed evidence.
5. Statements that no study was found for a topic are tied to the recorded
   searches and their date.

## 6. Classification of the retained literature

Each retained study is assigned along three axes and rated for maturity. The
assignments are in `visuals/table1-data.md`.

- **Capability (A1–A6; D1–D6 in the table).** Natural-language interfaces and
  code generation; agentic autonomous operation; embodied/physical AI; digital
  twins and VLM-based monitoring and inspection; safety, verification and
  guardrails; deployment (edge, retrofit, HMI).
- **Equipment class (E1–E5, or cross-equipment).**
- **Lifecycle stage.** Program/instruct, plan/setup, operate/control,
  monitor/maintain. A study may sit at more than one stage.
- **Maturity (L1–L5), cross-walked to technology readiness levels.**

| Level | Meaning | Evidence required | TRL |
|---|---|---|---|
| L1 | Concept or position | Conceptual proposal | 1–2 |
| L2 | Laboratory or simulation | Quantified benchmark | 3–4 |
| L3 | Physical testbed | Result on real equipment | 5–6 |
| L4 | Industrial pilot | Trial in a production context | 7–8 |
| L5 | Deployed | Routine production use | 9 |

A study is rated at the highest level for which its primary document provides
evidence, and laboratory success is never treated as pilot or deployment
evidence. Publications are the counting unit, not independent deployments.
General-purpose robot foundation models are treated as enablers and are not
counted in the map, and deployments outside the equipment-level scope (for
example, warehouse logistics) are not counted.
