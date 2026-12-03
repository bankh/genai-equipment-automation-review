# Search Log (SLR-grade)

Every search run is recorded here, one row per run, including low-yield runs.

## Scholar / semantic-search runs

Engine: semantic literature search ("ask a detailed research question" style). Date: 2026-07-15. Results captured verbatim in `scholar-prompts.md`.

| # | Date | Engine/DB | Question (see scholar-prompts.md) | Filters | # returned | # screened in | Notes |
|---|------|-----------|-----------------------------------|---------|-----------|---------------|-------|
| Q0 | 2026-07-15 | semantic search | Existing surveys/reviews of GenAI+agentic AI for equipment programming/control/operation | 2019–2026 | 10 | 10 | Many adjacent surveys; none framed by equipment class × lifecycle |
| Q1 | 2026-07-15 | semantic search | LLMs generating machine-executable programs (G-code, robot, PLC) from NL + accuracy | 2019–2026 | 10 | 10 | PLC codegen densest (Agents4PLC, LLM4PLC, AutoPLC, MetaIndux, Spec2Control) |
| Q2 | 2026-07-15 | semantic search | Agentic LLM systems for autonomous op (setup, tool/fixture, param opt, self-correct) | 2019–2026 | 10 | 10 | Xia et al. cluster; AutoMEX; multi-agent shopfloor; RELLM-IRP |
| Q3 | 2026-07-15 | semantic search | VLA / robot foundation models for machine tending, handling, assembly + LfD | 2019–2026 | 10 | 10 | VLAbot, machine-tending-from-demo, several VLA surveys |
| Q4 | 2026-07-15 | semantic search | Foundation/VLM + digital twins for inspection, anomaly detection, monitoring | 2019–2026 | 10 | 10 | Heavy on fault diagnosis + DT; transformer O&M; DefectTwin |
| Q5 | 2026-07-15 | semantic search | Verify/validate/guardrail AI-generated programs & LLM-driven control | 2019–2026 | 10 | 10 | Formal (nuXmv/PLCverif), temporal logic, RoboGuard, safety chip |
| Q6 | 2026-07-15 | semantic search | Deploying GenAI on equipment: edge/on-controller, retrofit, NL HMI, case studies | 2019–2026 | 10 | 10 | Edge LLM concrete plant, tire PdM case, retrofit CNC lathe |

**Raw hit count:** 70 (7 × 10). **Unique after cross-question dedup:** ~62 (overlaps: LLM4PLC/Agents4PLC appear in Q1+Q5; Fan et al. embodied in Q1+Q2+Q3; Kube RFM survey in Q0+Q3; Sadeqi Bajestani HITL in Q0+Q5).

## Deep-research runs

| # | Date | System | Prompt version | Report (not redistributed) | Notes |
|---|------|--------|----------------|-----------------|-------|
| DR1 | 2026-07-15 | Fable (deep research) | deep-research-prompts.md v1 | single report | Conservative; peer-reviewed anchors; explicit caveats; ~40 refs; flags 2026 arXiv IDs as unverified |
| DR2 | 2026-07-15 | Gemini (deep research) | deep-research-prompts.md v1 | single report | Detailed quantitative tables; 72 citations; many very recent 2026 arXiv IDs (2603–2607), each verified against the primary document before use |

## Verification of discovery-report candidates

- **High confidence (peer-reviewed, appear in scholar hits + reports):** LLM4PLC, Agents4PLC, AutoPLC, GLLM, ChatCNC, Xia et al. (ETFA/production), AnomalyGPT, RT-2, OpenVLA, Octo, π0, GR00T N1, Code as Policies, ProgPrompt, VLAbot, Learning Machine Tending from Demo, Foundation Models assist HRC assembly (Sci Reports).
- **Reported by one discovery system only, with precise metrics or recent preprint IDs:** RoboCritics (2603.06842), Correct-by-Construction G-Code / Separation Logic (2605.10568/2605.10437), Samani & Atkeson FDM (2603.22118), PGAI-CLMC, SAGE (2507.07939), LLM-3D Print (2408.14307), ARKNESS/CNCGPT (2506.13026), Few-Shot VLM G-code+HMI (2512.11296). Existence, authorship, venue, and every quantitative claim were checked against the primary document before any of these was cited; items that could not be confirmed were not cited.

## Focused runs (gap-filling phase)

Prompts: `deep-research-prompts-focused.md` (5 aspects F1–F5) + `scholar-prompts-focused.md` (QF1–QF5).

| # | Date | Engine/DB | Question | Filters | # returned | # screened in | Notes |
|---|------|-----------|----------|---------|-----------|---------------|-------|
| QF1 | 2026-07-15 | semantic search | AM thin cell | 2022–2026 | 10 | 9 | Cell fills for FDM (FDM-Bench, LLM-ADAM, MaViLa, Badini, AM-VLM); Altun review excluded (secondary) |
| QF2 | 2026-07-15 | semantic search | Metrology thin cell | 2022–2026 | 10 | 8 | Instrument-control frontier (ScanBot/ScanHD, AR-CMM, GUIDE-X, sLAVA); DMIS generation absent |
| QF3 | 2026-07-15 | semantic search | Real-time control counter-examples | 2022–2026 | 10 | 7 | **No true counter-example**; Huang npj scheduling = frontier; Josephthomasrajan excluded (inconsistent) |
| QF4 | 2026-07-15 | semantic search | Hybrid supervisory architectures | 2022–2026 | 10 | 9 | Latency budgets: deterministic <100 ms / LLM 1–8 s / fallback; Sinha, Graul, González-Potes, Hornyák, Nogueira&Skogestad |
| QF5 | 2026-07-15 | semantic search | Safety standards landscape | current | 10 | 9 | Peer-reviewed anchors: Mahler, de Koning (ISO/TR 22100-5), Wolny, Schmitt ML-FMEA, Fraunhofer |

| # | Date | System | Prompt version | Report (not redistributed) | Notes |
|---|------|--------|----------------|-----------------|-------|
| DRF1 | 2026-07-15 | Fable (deep research) | deep-research-prompts-focused.md v1 | single report | All 4 verdicts; confirmed absences stated explicitly; humanoids tiered w/ primary sources |
| DRF2 | 2026-07-15 | Gemini (deep research) | deep-research-prompts-focused.md v1 | single report | Concurs on verdicts; adds Senuma CD-SEM assistant, TS 22440 draft, ISO/WD 25785-1, UBTech gov sourcing. The two reports disagreed on the Figure cycle time (2 s vs 84 s) and on an EU AI Act application date; both points were resolved against the primary sources |

## Inclusion / exclusion criteria

- **Include:** equipment-level GenAI/agentic AI; demonstrated systems or substantive methods; 2019–2026 (foundational exceptions allowed); peer-reviewed or reputable preprint.
- **Exclude:** enterprise/factory-level only (MES, scheduling, supply chain) with no equipment tie-in; pure ML method papers with no manufacturing-equipment application; non-English; blog/marketing without evidence.
