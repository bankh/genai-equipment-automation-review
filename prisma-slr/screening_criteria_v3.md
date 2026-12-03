# Title/Abstract Screening Criteria v3 — PRISMA Database Search

This is the rule set the author audit applied. The LLM screen was run under
the earlier rule set in `screening_criteria.md`, which remains the record of
how that screen was run. The sections below state where the two differ and why.

## Why the audit rules differ from the screen's rules

The screen's rules were stricter than the symposium Call for Papers and stricter than
the review itself in three ways that the audit exposed.

1. **Level of abstraction was scattered across codes.** A multi-robot fleet
   scheduler was excluded as X3 (non-manufacturing robotics), a production-control
   paper without a language model as X2 (no generative model), and an MES framework
   as X1 (enterprise). The same boundary, equipment level versus system level, was
   being enforced under three names and could not be counted.
2. **X3 tested the application setting instead of the equipment.** "Benchmarking
   Large Language Model Reasoning in Indoor Robot Navigation" generates robot code
   from natural-language instructions and executes it on a mobile robot, which is
   equipment programming, yet it was excluded because the scene is an indoor
   dataset rather than a factory. The review already treats ProgPrompt and
   general-purpose robot foundation models as in scope, so the screen's rule
   contradicted the paper's own corpus.
3. **Equipment-level IoT had no home.** The CFP lists edge and on-controller
   deployment, retrofitting legacy equipment, and digital twins of equipment for
   monitoring, but the screen's rules never mentioned sensor nodes, edge gateways, or
   retrofit controllers, and E1–E5 gave them no class. A conveyor-belt IIoT power
   monitor was excluded as X6 while smart-city IoT platforms shared its keywords.

The author's corrections in the audit workbook also established a fourth
pattern: secondary syntheses (reviews, surveys, roadmaps, position papers) are
not primary evidence for the maturity map and are excluded under X6, with a note
that they may still serve as contextual literature.

## Scope principle

The symposium and the review sit at the **equipment and controller level**. The
single test that decides most boundary cases is:

> Does the AI act *through one machine's program, controller, or sensors*
> (equipment level), or does it *coordinate several equipment units or resources
> without touching any single one's control* (system level)?

A robot cell with a machine tool and a cobot is still equipment level and takes
the equipment class `cross`. A line, fleet, plant, or supply chain is system
level. The physical setting (factory, laboratory, warehouse, household dataset)
does not decide scope; the device class and what is done to it decide scope.

## Rule-based pre-filter (same as for the screen)

| Code | Rule |
|---|---|
| R1 | doc_type in {Conference Review, Editorial, Note, Meeting, Book, Books, Short Survey} |
| R2 | title marks retraction/erratum/corrigendum |
| R3 | non-English record |

## Inclusion (all must hold)

- **I1 — AI capability:** uses a generative or foundation model: LLM, VLM, VLA,
  multimodal foundation model, diffusion model applied to the equipment task, or
  an agentic system built on one. Classic ML/DL alone (CNN, LSTM, RL without a
  foundation model, GAN used only for data augmentation) does not qualify.
- **I2 — Equipment class:** the device is a class the symposium covers:
  machine tools/CNC (E1); industrial, collaborative, or mobile robots and
  manipulators (E2); additive manufacturing machines (E3); metrology and
  inspection equipment, including in-process and product inspection with imaging
  (E4); PLCs, motion controllers, and industrial controllers (E5); or several of
  these / shop-floor-generic equipment (cross). Equipment-attached IoT devices
  (sensor nodes, edge gateways, retrofit controllers) count under the class of
  the machine they instrument or actuate. The setting in which the device is
  used is not a criterion.
- **I3 — Lifecycle:** the work programs/instructs, plans/sets up,
  operates/controls, or monitors/maintains that device, or verifies or deploys
  AI that does so.
- **I4 — Study type:** primary contribution: implementation, experiment,
  benchmark with execution on or for the device, case study, or deployment.
  Secondary syntheses go to X6 (see below).

## Exclusion codes, applied in this order (first that applies)

The order matters. The level test (X1) now comes before the model test (X2), so
that a system-level paper is counted as system level whether or not it uses a
generative model. Per-code counts under this order therefore differ from the
screen's per-code counts, and the paper reports the two sets separately.

| Code | Label | Rule |
|---|---|---|
| X1 | Enterprise / factory / system level | The AI coordinates a line, cell-level schedule, fleet, plant, MES/ERP, supply chain, or IoT/cloud platform and does not act through any single machine's program, controller, or sensors. Includes multi-robot task allocation and fleet management, production scheduling and control, and process planning with no equipment interface. |
| X3 | Device or lifecycle out of scope | Either the device is not a covered class (surgical, medical, agricultural, domestic-appliance, vehicle, UAV, smart-grid, building) **or** nothing is programmed, set up, operated, or monitored on a covered device (e.g., social-robot dialogue, human-robot trust studies with no robot task, pure perception without a robot action). A mobile robot or manipulator whose program or controller the AI produces or drives is **in** scope regardless of setting. |
| X2 | No generative/foundation model | Classic ML/DL, rule-based, or pure optimization at equipment level. |
| X4 | Design-only | Text-to-CAD, generative design, or simulation-only work with no pathway to programming, controlling, or monitoring a machine. CAD/CAM-to-machine workflows that reach a toolpath, G-code, or machine setup are **in** scope (CFP bullet). |
| X5 | Wrong artifact type | Editorial, tutorial announcement, whole proceedings, dataset paper with no execution on or for a device. |
| X6 | Secondary synthesis or otherwise out of scope | Reviews, surveys, roadmaps, bibliometric studies, and position papers (note "secondary synthesis; contextual literature"); also education, business analysis, and software engineering not targeting industrial controllers. |

## Decisions the audit settled

- **Benchmark-only VLM inspection** (MVTec-style datasets, no physical
  instrument): **INCLUDE** under A4 × E4. In-process inspection and anomaly
  detection is a CFP bullet, the frozen corpus includes AnomalyGPT, and product
  inspection with imaging is inspection equipment for the purpose of E4.
- **Equipment-level IoT**: INCLUDE. Capability is usually A6 (deployment: edge,
  retrofit, HMI) or A4 (monitoring); equipment class is the host machine, or
  `cross` for generic shop-floor sensing. IoT platforms, networks, and edge-cloud
  continua with no named machine are X1.
- **Generic robot programming, navigation, manipulation, and task planning
  with LLM/VLM/VLA**: INCLUDE under E2 when the model produces or drives the
  robot's program, plan, or controller, whatever the scene.
- **Reviews and surveys**: X6, even when their scope satisfies I1 and I2.

## MAYBE

Reserved for records where I1 and I2 are plausible but the title and abstract
cannot settle them (typically "LLM agent for smart manufacturing" with no stated
device, or a robot paper whose model class is unclear). MAYBEs go to full-text
screening.

## Audit protocol

1. All INCLUDEs and MAYBEs and a seeded 5% sample of EXCLUDEs are reviewed by an
   author in `human_audit.xlsx`; a row counts as audited only when its
   `Reviewed` cell is `yes`.
2. The LLM screen set aside 1,523 records as non-manufacturing settings
   (its code X3), 832 of them with robot, navigation, manipulation, grasping,
   or task planning in the title. We assess this group through the same seeded
   sample, because the database search is supplementary to the
   Design-OS corpus, which carries the findings and the maturity map, and a
   sample-based assessment with its result reported in the paper is sufficient
   for a coverage check. The sample holds 80 of these records, and the audit
   retained 24 (22 robot studies outside factory settings). The remaining
   1,443 stay outside the retained set. Its robot counts are observed counts
   in the audited subset, and additional eligible records may remain. The
   paper states this boundary in Sec. 2.
3. The released workbook lists the MODEL (LLM screen) and HUMAN (author audit)
   decision, exclusion code, and taxonomy labels side by side for every audited
   record.
