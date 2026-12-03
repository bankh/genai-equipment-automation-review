# Maturity assignment table (data behind the heatmap and Appendix B)

This table is the source for the heatmap and matches Appendix B. It contains 55 mapped publications (54 at L2–L4 and one L1 method) plus one separately marked vendor pilot. Publications are the counting unit, not independent deployments. Seven entries are cross-equipment and are not assigned to equipment-specific cells. General robot foundation models and contextual references remain outside these counts.

Capability notation: D1–D6 in this source correspond to A1–A6 in the manuscript. Maturity: L1 concept/method; L2 quantified laboratory/simulation/benchmark; L3 physical testbed; L4 industrial pilot; L5 routine deployment. The TRL cross-walk is indicative. Tier: PR peer-reviewed; PP preprint; NR published proceedings paper without peer review; VP vendor-primary.

## Assignments (55 publications + 1 vendor row)

| Bib key | D | E | Lifecycle | Mat. | Tier | Basis for maturity |
|---|---|---|---|---|---|---|
| abdelaal2025gllm | D1 | E1 | program | L2 | PP | fine-tuned model + validation checks, offline eval |
| vsket2025large | D1 | E1 | program | L2 | PR | GPT G-code eval in CAM, simple parts |
| syniawa2026semi | D1 | E2 | program | L3 | PR | Basic ABB robot executions support L3; the 95% headline remains simulation-only. |
| liang2023code | D1 | E2 | program/operate | L3 | PR | physical robot demonstrations (ICRA) |
| singh2022progprompt | D1 | E2 | program | L3 | PP | Qualitative physical robot trials support L3; the main benchmark is simulated and physical feedback is disabled. |
| fakih2024llm4plc | D1 | E5 | program | L3 | PR | FischerTechnik physical testbed |
| liu2026agents4plc | D1 | E5 | program | L2 | PR | benchmark + formal verification, no physical run |
| ren2025metaindux | D1 | E5 | program | L2 | PR | ST4Indux dataset eval |
| yang2025autoplc | D1 | E5 | program | L2 | PR | 914-task compile benchmark (TIA/CODESYS) |
| koziolek2025spec2control | D1 | E5 | program | L2 | PP | Plant-inspired narratives and commercial engineering tests do not establish an operating equipment pilot; FBD verification is explicitly missing. |
| zhao2026large | D2 | E1 | plan/operate | L3 | PR | physical shopfloor, Siemens/FANUC CNC |
| fan2025embodied | D2 | E2 | plan/operate | L2 | PR | simulation, GPT-4 agent 81.88% |
| nithya2026reinforcement | D2 | E2 | operate | L2 | PR | The reported task evaluation is explicitly simulated. |
| fan2025automex | D2 | E3 | plan/operate | L3 | PR | real MEX printer end-to-end workflow |
| samani2026programming | D2 | E3 | plan | L3 | PP | Qualitative physical-print subset; headline comparison covers 100 simplified objects and feasibility vetoes, not 100 physical prints. |
| badini2023assessing | D2 | E3 | plan | L3 | PR | ChatGPT-optimized G-code printed on a Sharebot QXXL against a failed baseline; one qualitative physical comparison. |
| xia2025control | D2 | E5 | plan/operate | L3 | PR | Physical production-system implementation; command-learning accuracy is separate from reliable direct control. |
| xia2024incorporating | D2 | E5 | plan/operate | L3 | PP | IAS Stuttgart physical modular system |
| xia2024applying | D2 | E5 | plan/operate | L3 | PR | production case study (atp) |
| graul2026ai | D2 | E5 | plan/operate | L2 | PR | Scripted proof of concept uses a simulated OPC UA pump server and single-run timings. |
| wang2024data | D2 | X | operate/monitor | L4 | PR | zinc-smelting intelligent-factory workshop |
| vyas2025autonomous | D2 | E5 | operate | L3 | PR | TCLab physical lab platform + FSM recovery |
| wang2026vlabot | D3 | E2 | program/operate | L3 | PR | gear assembly + peg insertion, real cell |
| odabasi2025learning | D3 | E2 | program | L3 | PR | UR5e machine tending from AR demo |
| ji2024foundation | D2 | E2 | plan | L3 | PR | satellite-component assembly, physical |
| qi2026llm | D3 | E2 | operate | L3 | PR | belt-drive deformable assembly, physical |
| *Figure×BMW* (bmw2026figure; figure2025production) | D3 | E2 | operate | **L4†** | VP | 11-mo Spartanburg pilot; on-page-verified figures only |
| erfani2026large | D4 | E1 | monitor | L2 | PR | virtual machine cell (semantic DT) |
| jadhav2025llm | D4 | E3 | operate/monitor | L3 | PR | real FDM printer closed-loop correction |
| fan2025mavila | D4 | X | monitor | L2 | PR | Reported quantitative evaluation uses image/parameter benchmarks; the agentic example is simulated, without demonstrated online manufacturing control. |
| eslaminia2024fdm | D4 | E3 | monitor | L2 | PP | FDM-Bench benchmark |
| gu2024anomalygpt | D4 | E4 | monitor | L2 | PR | MVTec-AD/VisA benchmarks |
| zang2025sage | D4 | E4 | monitor | L2 | PR | MANTA/MPDD benchmarks |
| mandal2025evaluating | D4 | E4 | operate/monitor | L3 | PR | physical AFM instrument driven by agents |
| senuma2026llm | D1 | E4 | program | L3 | PR | CD-SEM recipe assistant, operator eval (60.4%) |
| chen2025scanbot | D4 | E4 | plan | L2 | PP | instruction-conditioned scanning dataset/benchmark |
| chen2026task | D4 | E4 | plan | L2 | PP | MLLM parameter-recommendation benchmark; nongenerative ScanHD comparator. |
| xu2026deep | D4 | X | monitor | L2 | PR | DT-generated vibration data, multi-dataset eval |
| lee2026correct | D5 | E1 | program | L1 | PP | Specific formal framework retained under substantive-method criterion; comprehensive empirical benchmarking is future work. |
| pour2025few | D5 | E1 | program/monitor | L2 | PP | Sixteen G-code/HMI screenshot pairs from a real lathe establish a benchmark, not a live safety interlock. |
| ravichandran2026safety | D5 | E2 | operate | L3 | PR | RoboGuard on physical robots |
| yang2024plug | D5 | E2 | operate | L3 | PR | LTL safety chip, physical robot (ICRA) |
| kim2026robocritics | D5 | E2 | program | L3 | PR | UR3e physical trajectory critics (HRI) |
| eslaminia2026llm | D5 | E3 | program | L2 | PP | pre-print G-code screening (87.5%) |
| schall2026safe | D5 | E5 | operate | L2 | PR | Validation uses synthetically generated benchmark data, not production SCADA or physical process execution. |
| lim2026logic | D5 | X | plan | L2 | PP | TL+DES verification of task allocation |
| jeon2025chatcnc | D6 | E1 | monitor | L3 | PR | One shop-floor CNC machine (HAAS VF-10); nine researcher-posed questions, five repeats; no production pilot or operator trial. |
| patel2024open | D6 | E1 | monitor | L3 | PR | legacy CNC lathe retrofit case |
| hoang2026knowledge | D6 | E1 | plan | L2 | PR | Offline document-grounded process-planning QA; closed-loop decision support remains future work. |
| hidalgo2025multimodal | D6 | E5 | monitor | L4 | PR | Three-week single-site read-only query assistant; no control commands. |
| hidalgo2026local | D6 | E5 | monitor | L4 | PR | Single-site follow-on to the first concrete-plant study; 15 query types, three repeats per type. |
| kiangala2024experimental | D6 | X | monitor | L2 | PR | Experimental equipment data are loaded manually from CSV; query evaluation is not live equipment integration. |
| alanazi2025industrial | D6 | X | monitor | L3 | NR | Edge PoC (AI cameras, drones, handheld LLM assistant) in a controlled environment; no controller integration; SPE proceedings paper not peer-reviewed by the society. |
| gonzalez2026hybrid | D6 | E5 | operate/monitor | L4 | PR | 6-month beverage-plant CIP deployment |
| hornyak2026plc | D5 | E5 | operate | L2 | PR | Simulation case study of PLC-controlled motor speed regulation with fault scenarios; qualitative. |
| jagdish2026harnessing | D4 | X | monitor | L4 | PR | tire-plant PdM deployment (process equip.) |

## Cell matrix (publication count / maximum maturity)

| D / E | E1 CNC | E2 Robots | E3 AM | E4 Metrology | E5 Controllers | Cross |
|---|---|---|---|---|---|---|
| D1 | 2 / L2 | 3 / L3 | — | 1 / L3 | 5 / L3 | 0 |
| D2 | 1 / L3 | 3 / L3 | 3 / L3 | — | 5 / L3 | 1 |
| D3 | — | 3 / L3 + L4† | — | — | — | 0 |
| D4 | 1 / L2 | — | 2 / L3 | 5 / L3 | — | 3 |
| D5 | 2 / L2 | 3 / L3 | 1 / L2 | — | 2 / L2 | 1 |
| D6 | 3 / L3 | — | — | — | 3 / L4 | 2 |

Totals: E1=9, E2=12, E3=6, E4=6, E5=15, X=7; 48 equipment-specific + 7 cross-equipment = 55 publications. Vendor pilot excluded from these totals.

## Counting notes

The cumulative dissertation, the railway inspection example, the mixed cyberphysical architecture, the practitioner survey, and the cross-sector case synthesis are cited in the paper as context and are not counted here. The ScanHD study is counted as a benchmark, not as a generative controller. The two concrete-plant studies, and the reports from the Xia group, share research or deployment lineage; their paper counts must not be read as independent replications.
