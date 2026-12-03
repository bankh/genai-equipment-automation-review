# Deep Research — Single Report Prompt

**How to use:** Paste the prompt below into **one** deep-research system. Run it **once**. Use the resulting report to identify candidates only: verify each candidate against its primary document before adding it to `references.bib`, and log the run in `search-log.md`.

The report is organized by **six capability aspects** (the taxonomy backbone). Within each aspect the report should cross-cut the two other taxonomy axes: **equipment class** (machine tools/CNC · industrial & collaborative robots · additive manufacturing · metrology/inspection · controllers/PLC) and **automation lifecycle stage** (program/instruct → plan/setup → operate/control → monitor/inspect/maintain).

---

## Addressed Aspects

1. **NL/LLM & foundation-model interfaces and code generation** — conversational programming; automated G-code / toolpath generation; robot / PLC / CNC code synthesis; CAD/CAM-to-machine workflows.
2. **Agentic AI for autonomous equipment operation** — setup planning; tool & fixture selection; process-parameter optimization; self-correcting / closed-loop execution; multi-agent orchestration.
3. **Embodied / physical AI** — vision-language-action (VLA) models; robot foundation models; skill learning from demonstration; autonomous machine tending, material handling, assembly.
4. **Foundation models + digital twins, and VLM-based monitoring/inspection** — model-in-the-loop simulation & control; in-process inspection; anomaly detection; operator-facing explanations.
5. **Safety, trustworthiness, verification & guardrails** — verification of AI-generated equipment programs; guardrails for AI-driven control; reliability; standards/compliance; human oversight.
6. **Deployment realities** — edge / on-controller model deployment; retrofitting legacy equipment; human–machine collaboration (NL HMIs, operator copilots, AI-generated training/troubleshooting); benchmarks, datasets, open testbeds; industrial case studies & lessons learned.

---

## Copy-paste Prompt

> **Role:** You are a manufacturing-automation and AI research analyst.
>
> **Task:** Produce ONE comprehensive, well-cited literature report on the application of **generative AI (LLMs, VLMs, vision-language-action models, and other foundation models) and agentic AI architectures to the design, programming, control, and operation of manufacturing *equipment*** — machine tools and CNC, industrial and collaborative robots, additive manufacturing systems, metrology/inspection equipment, and their controllers/PLCs. Scope is the **equipment level**, not enterprise/factory-level AI (MES, scheduling, supply chain) except where it touches the equipment boundary. Emphasize **demonstrated** systems and results (2019–2026, weighted to 2022–2026), and include foundational/background work where needed.
>
> **Organize the report by these six aspects**, and within each aspect explicitly note (a) which **equipment class** the work targets and (b) which **automation lifecycle stage** it addresses (program/instruct, plan/setup, operate/control, monitor/inspect/maintain):
> 1. NL/LLM & foundation-model interfaces and code generation (conversational programming; G-code/toolpath generation; robot/PLC/CNC code synthesis; CAD/CAM-to-machine).
> 2. Agentic AI for autonomous equipment operation (setup planning; tool/fixture selection; process-parameter optimization; self-correcting/closed-loop execution; multi-agent orchestration).
> 3. Embodied/physical AI (VLA models; robot foundation models; learning from demonstration; machine tending, material handling, assembly).
> 4. Foundation models + digital twins, and VLM-based monitoring/inspection (model-in-the-loop simulation/control; in-process inspection; anomaly detection; operator-facing explanations).
> 5. Safety, trustworthiness, verification & guardrails (verifying AI-generated programs; guardrails for AI-driven control; reliability; relevant standards; human oversight).
> 6. Deployment realities (edge/on-controller deployment; retrofitting legacy equipment; NL HMIs and operator copilots; AI-generated training/troubleshooting; benchmarks, datasets, testbeds; industrial case studies and lessons learned).
>
> **For each aspect provide:** (i) a synthesis of the state of the art; (ii) the most important papers/systems with full citation details (authors, title, venue, year, DOI/arXiv id if available) — prefer peer-reviewed and reputable preprints; (iii) concrete demonstrated capabilities and reported quantitative results/benchmarks; (iv) limitations and open problems.
>
> **Also provide, at the end:** (A) a **cross-cutting synthesis table** mapping representative works onto the three taxonomy axes (capability aspect × equipment class × lifecycle stage); (B) the **major open research challenges** in reliability, verification, safety, and human–machine interaction at the equipment level; (C) any **existing surveys/reviews** on adjacent topics and how they differ from an equipment-level GenAI/agentic review; (D) notable **benchmarks, datasets, and open testbeds**.
>
> **Format:** Structured report with headed sections per aspect, a references list with complete metadata, and the summary table. Flag any claim you are uncertain about. Prefer primary sources over blogs; if you cite a company/product, note the evidence level.

---

## After running

- Log the run in `search-log.md` (date, system, prompt version).
- Treat the report as a list of candidates. Verify each one against its primary document before adding it to `references.bib`.
- Take quantitative claims from the primary document, never from the report.
