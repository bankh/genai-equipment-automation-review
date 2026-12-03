# Focused Deep Research — Single Report Prompt (Gap-Filling Phase)

**Context:** Follow-up to the initial landscape search. After the landscape results were classified on the taxonomy, this focused run fills the gaps that remained: additive manufacturing, metrology, real-time control, safety standards, and primary sources for vendor deployments. **How to use:** paste the prompt below into **one** deep-research system, run **once**, and log the run in `search-log.md` (Focused runs section).

---

## Addressed Aspects (gap-driven)

1. **F1 — GenAI/agentic AI for additive manufacturing equipment.** Beyond classical-ML in-situ monitoring: LLM/VLM/agentic systems that plan, parameterize, control, or correct AM machines (FDM/L-PBF/DED/binder jetting) — build preparation, parameter optimization, closed-loop correction, G-code/toolpath for AM.
2. **F2 — GenAI/VLM for metrology & inspection equipment.** Foundation-model work targeting metrology *equipment* specifically: CMMs, in-line gauging, optical/laser scanners, semiconductor metrology (CD-SEM, overlay), surface metrology — measurement planning, program generation (e.g., DMIS), interpretation, equipment-facing (not generic image anomaly detection).
3. **F3 — Real-time closed-loop GenAI equipment control at high maturity.** Any demonstrated cases of generative/LLM/VLA-driven *real-time* closed-loop control of physical manufacturing equipment at industrial-pilot maturity or beyond — i.e., counter-examples to "operate/control is stuck at lab PoC." Include latency architectures making it feasible (hierarchical control, LLM-supervisory + deterministic inner loop).
4. **F4 — Safety standards & regulatory landscape for AI-driven equipment.** What standards or drafts exist or are in progress governing AI/GenAI in machinery control: ISO 10218:2025 revision, ISO/TS 15066, IEC 61508 vs. learned software, ISO/IEC 22989 / 23894 / 42001, ISO/PAS 8800 (road vehicles analogy), UL 3300, NIST AI RMF manufacturing profiles, EU AI Act high-risk machinery classification, ANSI/A3 robot safety work. **Explicitly answer: is there a GenAI-specific equipment safety standard, yes or no?**
5. **F5 — Primary sources for vendor humanoid/embodied deployments.** Citable primary sources (press releases, technical whitepapers, case-study pages, earnings-call transcripts, credible trade-press with named sources) for: Figure at BMW Spartanburg; Tesla Optimus internal deployment; Agility Digit at GXO/Amazon; Apptronik/Mercedes; UBTech in EV plants; any others. For each: what is *actually documented* (tasks, shift lengths, quantities) vs. announced.

---

## Copy-paste Prompt

> **Role:** Research analyst for a review paper on generative & agentic AI for manufacturing equipment automation. The broad landscape is already mapped; this is a **targeted gap-filling** run. Be precise and conservative; if nothing exists in an area, say so explicitly — "confirmed absence" is a valid and valuable answer.
>
> **Task:** Produce ONE report covering these five aspects:
>
> 1. **GenAI/agentic AI for additive manufacturing equipment** (FDM, L-PBF, DED, binder jetting): LLM/VLM/agent systems for build prep, parameter selection, closed-loop correction, AM toolpath/G-code generation. Exclude purely classical-ML defect detection unless it feeds a generative/agentic loop. List every substantive paper 2022–2026 with full citation metadata (authors, title, venue, year, DOI/arXiv).
> 2. **GenAI/VLM for metrology and inspection equipment**: work targeting the *equipment* — CMM measurement-plan/DMIS program generation, in-line gauging, scanner control, semiconductor metrology (CD-SEM, overlay), surface metrology — not generic image-based anomaly detection. List every substantive paper; if the area is genuinely sparse, state that clearly.
> 3. **Real-time closed-loop generative-AI equipment control at industrial maturity**: any demonstrated cases beyond lab proof-of-concept (real production or pilot lines, sustained operation). Include hybrid architectures (LLM supervisory layer + deterministic real-time inner loop) and their reported latencies. If no case exceeds lab maturity, state that explicitly — this confirms a key claim of our review.
> 4. **Safety standards & regulatory landscape for AI in machinery/equipment control**: current status of ISO 10218:2025 (robot safety revision), ISO/TS 15066, IEC 61508 applicability to learned/generative software, ISO/IEC 22989, 23894, 42001, UL 3300, NIST AI RMF (+ any manufacturing profile), EU AI Act machinery classification, relevant ANSI/A3/RIA work. **Answer directly: does any published or in-draft standard specifically govern generative-AI-produced control code or GenAI-driven equipment operation? Yes/no, with evidence.**
> 5. **Primary sources for vendor humanoid/embodied-AI factory deployments**: for Figure×BMW, Tesla Optimus, Agility Digit×GXO/Amazon, Apptronik×Mercedes, UBTech, and similar — find the most *primary* citable source (company press release, whitepaper, SEC filing, named-source trade article) and summarize exactly what is documented vs. merely announced (tasks, duration, scale, metrics). Flag marketing claims lacking specifics.
>
> **For every aspect:** full citation metadata; label each source peer-reviewed / preprint / standard / vendor-primary / trade-press; flag uncertainty. **Window:** 2022–2026 (standards: current status as of mid-2026).
>
> **Format:** headed sections per aspect; a summary table per aspect; explicit "confirmed absent / sparse" statements where applicable; complete reference list.

---

## After running

- Log the run in `search-log.md` (Focused runs section).
- Treat the report as a list of candidates. Verify each one against its primary document before adding it to `references.bib`.
- For vendor deployments (F5), cite the primary source, never the deep-research report.
