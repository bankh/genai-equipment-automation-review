# Scholar Prompts — Focused (Gap-Filling Phase)

**How to use:** one detailed natural-language research question per prompt; paste **one at a time** into the semantic search engine (never combine two questions). Log each run in `search-log.md` (Focused runs). Window 2022–2026 where the engine supports date filters.

*Note:* Vendor primary sources are **not** included here — press releases and whitepapers are not indexed by scholarly engines; the focused deep-research prompt (aspect F5) and direct web search handle it.

---

### QF1 — Additive manufacturing thin cell
> How have large language models, vision-language models, or agentic AI systems been used to plan, parameterize, or control additive manufacturing machines — such as FDM, laser powder bed fusion, or directed energy deposition systems — including build preparation, process parameter selection, and closed-loop defect correction during printing?

*Why:* Fills/confirms the E3 thin cell; deliberately excludes classical-ML-only monitoring by asking for generative/agentic involvement.

#1
TITLE: Llm-3D print: large language models to monitor and control 3D printing
AUTHORS: Y Jadhav, P Pak, AB Farimani - Additive Manufacturing, 2025 - Elsevier
ABSTRACT: Introduces a process monitoring and control framework that uses Large Language Models (LLMs) as autonomous controllers for material extrusion (MEX) additive manufacturing, addressing challenges in generalization across different printers and sensors.Process Parameter Adjustment: Employs LLMs to evaluate print quality from sequential images, detect and classify emerging failure modes, and query and modify relevant operating parameters of the 3D printer using in-context learning and iterative prompt-reason refinement.Closed-Loop Defect Correction: Validated the LLM-based agents' ability to reliably identify common 3D printing errors (inconsistent extrusion, stringing, warping, poor layer adhesion), determine their causes, and autonomously correct them, matching expert-level accuracy and recognizing errors earlier.

#2
TITLE: AI-driven innovations in 3D printing: Optimization, automation, and intelligent control
AUTHORS: F Altun, A Bayar, AK Hamzat, R Asmatulu, Z Ali… - … of Manufacturing and …, 2025 - mdpi.com
ABSTRACT: Explains that Large Language Models (LLMs), such as GPT-4 agents, can analyze visual diagnostics from layer-by-layer camera images and print metrics to identify defects and adjust printer settings like speed, flow rate, or temperature for subsequent layers.Closed-Loop Intelligent Control: Details that closed-loop control systems powered by AI, including those using deep neural networks or reinforcement learning (RL) agents, continuously adjust print parameters such as temperature, speed, or flow based on live data, moving away from fixed pre-set values.ML for FDM Parameter Optimization: Mentions that machine learning techniques, such as Random Forest regressors combined with genetic algorithms, are used to optimize fused deposition modeling (FDM) parameters for multiple objectives, including boosting predictive accuracy of mechanical properties like tensile strength.

#3
TITLE: AutoMEX: Streamlining material extrusion with AI agents powered by large language models and knowledge graphs
AUTHORS: H Fan, J Huang, J Xu, Y Zhou, JYH Fuh, WF Lu, B Li - Materials & Design, 2025 - Elsevier
ABSTRACT: Proposes AutoMEX, a framework that integrates large language models as AI agents to automate the Material Extrusion (MEX) process, a type of additive manufacturing.Process Parameter Recommendation: Enables LLMs to provide expert recommendations on material selection, process parameters, and design considerations by utilizing a knowledge graph derived from scientific literature.End-to-End Workflow: Demonstrates a complete workflow with minimal human intervention, including CAD model generation, printing parameter recommendation, slicing, and machine operation.

#4
TITLE: LLM-3D Print: Large Language Models to Monitor and Control 3D Printing
AUTHORS: AB Farimani, P Pak - 2024 - assets-eu.researchsquare.com
ABSTRACT: Presents a process monitoring and control framework that uses pretrained Large Language Models (LLMs) alongside Fused Deposition Modeling (FDM) 3D printers to detect and address printing defects.Image-Based Quality Evaluation: Explains that the LLM evaluates print quality by analyzing captured images after each layer or print segment, identifying failure modes, and then querying the printer to optimize process parameters for correction.Optimizing Process Parameters: Details that the system can optimize print parameters, such as nozzle temperature, print speed, extrusion rate, and Z-offset, on-the-fly to ensure a smooth surface finish and consistent material deposition across different materials and geometries.

#5
TITLE: MaViLa: Unlocking new potentials in smart manufacturing through vision language models
AUTHORS: H Fan, C Liu, NE Janvisloo, S Bian, JYH Fuh… - Journal of Manufacturing …, 2025 - Elsevier
ABSTRACT: Introduces a Vision Language Model (VLM) called MaViLa that is specialized for the smart manufacturing domain, aiming to bridge the gap in system-level understanding for autonomous planning and execution.Additive Manufacturing Quality Control: Applies the MaViLa model to address quality assurance in additive manufacturing (AM) by performing defect detection, parameter classification (flow rate, speed, offset, temperature), and in-situ and ex-situ analysis.Closed-Loop Defect Correction: Addresses the limitations of traditional quality assurance in additive manufacturing by integrating visual and natural language processing to identify defects in live camera feeds and generate natural language descriptions for prompt corrective action.

#6
TITLE: Programming Manufacturing Robots with Imperfect AI: LLMs as Tuning Experts for FDM Print Configuration Selection
AUTHORS: EU Samani, CG Atkeson - arXiv preprint arXiv:2603.22118, 2026 - arxiv.org
ABSTRACT: Introduces a closed-loop approach that treats a large language model (LLM) as a source of tuning expertise for fused deposition modeling (FDM) print configurations.LLM in Optimization Loop: Embeds the LLM within a Bayesian optimization loop, where an evaluator scores print configurations and returns structured diagnostics that the LLM uses to propose natural-language adjustments.Natural Language to Action: Develops a guidance compiler that converts the natural-language guidance from the LLM into machine-actionable guidance for the Bayesian optimization process.

#7
TITLE: A vision-language model as embodied manufacturing agent
AUTHORS: J Qian - mlmi.eng.cam.ac.uk
ABSTRACT: Introduces LLaVA-IntelliPrint, a framework that integrates Vision-Language Models (VLMs) and Large Language Models (LLMs) to provide continuous, automated quality assurance during the Additive Manufacturing process.FDM Process Control: Develops a Vision-Language Model to comprehend the Fused Deposition Modelling (FDM) printing process, estimate key parameters like flow rate, and diagnose defects with natural language corrective suggestions.Embodied Manufacturing Agent: Focuses on developing the VLM as an embodied manufacturing agent that identifies and corrects errors through natural language interaction, including queries about extrusion quality and printing corrections.

#8
TITLE: AI-Driven 3D Printing: Generative Gcode for Quality and Efficiency
AUTHORS: S Haque, MH Tanveer, RC Voicu - SoutheastCon 2025, 2025 - ieeexplore.ieee.org
ABSTRACT: Demonstrates that generative Large Language Models (LLMs) can parse, synthesize, and optimize printing instructions (Gcode) to balance objectives like print strength, dimensional accuracy, and defect minimization, serving as an alternative to human-engineered slicing parameters.Predictive Closed-Loop System: Integrates a continuous feedback loop where a predictive model evaluates the generated Gcode scripts for potential print outcomes, supporting the development of closed-loop systems that autonomously adjust printing parameters mid-build.FDM Additive Manufacturing: Explores the application of AI-driven Gcode generation within the context of Fused Deposition Modeling (FDM) systems, noting that the underlying concepts are broadly applicable across different printing modalities like Stereolithography (SLA) or Selective Laser Sintering (SLS).

#9
TITLE: Agentic multimodal LLM-augmented expert system with physics-aware dual-index RAG for metal additive manufacturing
AUTHORS: Z Zeng, Y Li, S Yu, W Liu, HC Zhang… - Available at SSRN … - papers.ssrn.com
ABSTRACT: Introduces the Additive Manufacturing-Vision Language Model (AM-VLM), an agentic multimodal expert system designed for metal additive manufacturing, which integrates mechanistic literature and melt pool evidence using a physics-aware dual-index retrieval-augmented generation.Knowledge-Data Diagnosis: Utilizes a synergistic knowledge-data diagnosis pipeline that couples monitoring-derived evidence with mechanism-grounded reasoning to provide defect identification, root-cause attribution, and parameter-level mitigation suggestions for processes like directed energy deposition (DED) and laser powder bed fusion (LPBF).LLM/VLM Capabilities: Outlines that large language models (LLMs) and vision language models (VLMs) offer actionable guidance by synthesizing dispersed literature, machine logs, and sensor streams, enabling evidence-based troubleshooting and process development in metal additive manufacturing.

#10
TITLE: Assessing the capabilities of ChatGPT to improve additive manufacturing troubleshooting
AUTHORS: S Badini, S Regondi, E Frontoni, R Pugliese - Advanced Industrial and …, 2023 - Elsevier
ABSTRACT: Explores the use of the Large Language Model (LLM) ChatGPT to address challenges and improve the efficiency of Gcode generation in Additive Manufacturing (AM), specifically for Fused Filament Fabrication (FFF), also known as Fused Deposition Modeling (FDM).Parameter Optimization: Demonstrates the capability of ChatGPT to be trained on existing Gcode data to generate optimized Gcode and to analyze and optimize printing parameters such as temperature, speed, bed temperature, layer thickness, and material flow.Troubleshooting FFF Defects: Evaluates ChatGPT's expertise in technical matters related to FFF, focusing on issues like bed detachment, warping, and stringing for thermoplastic polyurethane polymers.

---

### QF2 — Metrology equipment thin cell
> Has anyone applied large language models or vision-language models to metrology equipment tasks such as generating coordinate measuring machine measurement plans or DMIS programs, controlling optical or laser scanners, or interpreting semiconductor metrology data like CD-SEM or overlay measurements?

*Why:* Targets equipment-facing metrology GenAI (not generic anomaly detection); confirms or fills the E4 thin cell.

#1
TITLE: Task-Aware Scanning Parameter Configuration for Robotic Inspection Using Vision Language Embeddings and Hyperdimensional Computing
AUTHORS: Z Chen, D Gorsich, MP Castanier, Y Zhang… - arXiv preprint arXiv …, 2026 - arxiv.org
ABSTRACT: Applies vision-language models, specifically CLIP, to extract embeddings from visual observations and natural-language inspection instructions for configuring robotic laser profilers.Addresses Laser Scanner Control: Formulates the problem as instruction-conditioned sensing parameter recommendation, where a pre-scan RGB observation and a natural-language instruction infer the discrete configuration over key parameters of a robot-mounted profiler.MLLM Evaluation for Metrology: Evaluates multimodal large language models (MLLMs) such as Qwen3-VL for laser scanning parameter prediction, although they performed poorly compared to the proposed ScanHD framework.

#2
TITLE: Augmented Reality-Based Training System Using Multimodal Language Model for Context-Aware Guidance and Activity Recognition in Complex Machine …
AUTHORS: W Ahmed, Q Peng - Designs, 2026 - mdpi.com
ABSTRACT: Proposes a novel Augmented Reality (AR)-based training system that integrates a Multimodal Large Language Model (MLLM) and prompt engineering to provide real-time guidance for complex machine operations.CMM Application Case Study: Describes a case study where the proposed system was applied to Coordinate Measuring Machine (CMM) operation training to assess its effectiveness and usability.Real-time Guidance and Dimension Estimation: Utilizes the MLLM to interpret real-time machine feedback, user activity, and technical text to generate task-specific contextual digital overlays and estimate workpiece feature dimensions during CMM operation.

#3
TITLE: ScanBot: Towards Intelligent Surface Scanning in Embodied Robotic Systems
AUTHORS: Z Chen, Y Zhang, FJ Piran, Q Zhou, J Tang… - arXiv preprint arXiv …, 2025 - arxiv.org
ABSTRACT: Introduces ScanBot, a dataset for instruction-conditioned, high-precision surface scanning using a robot-mounted 3D laser scanner, directly addressing the application of vision-language models to control metrology equipment.VLA Model Benchmarking: Benchmarks a range of multimodal large language models (MLLMs) and vision-language action (VLA) models on generating stable scanning trajectories and predicting scanner parameters based on natural language instructions, demonstrating the current state of applying these models to metrology tasks.Instruction-Guided Metrology: Frames the laser scanner as an active agent that must interpret natural-language instructions, localize target regions, select appropriate sensor parameters, and execute smooth scanning trajectories for tasks such as defect detection and geometric tolerance verification.

#4
TITLE: How Should a Robot Configure Its Laser Scanner for Inspection?
AUTHORS: Z Chen, D Gorsich, MP Castanier, Y Zhang… - arXiv preprint arXiv …, 2026 - arxiv.org
ABSTRACT: Applies a vision-language model (VLM) for instruction-conditioned sensing decisions to control a laser profiler mounted on a robotic arm for inspection and dimensional verification.Zero-Shot MLLM Evaluation: Evaluates multimodal large language models (MLLMs), including Qwen3-VL, in a zero-shot setting to predict scanner parameters from image-instruction pairs for laser-based measurement tasks.Instruction-Conditioned Sensing: Formulates scanner configuration as a sensing decision using a pre-trained vision-language model (OpenAI CLIP) to extract paired image and natural-language text embeddings for determining optimal sensor parameters.

#5
TITLE: AI Enhanced Quality Assurance Reporting of Surface Deviation Data in Optical 3D Inspection
AUTHORS: MH Muntean, VI Bocanet, D Fratila - IFIP International Conference on …, 2025 - Springer
ABSTRACT: Presents an AI-assisted methodology using both large language models (LLMs) and vision-language systems to interpret quality inspection results, specifically deviation reports generated from CAD-vs-Mesh analyses, which is a task associated with metrology equipment.3D Optical Scanning Data: Describes a multi-agent framework where AI agents analyze and return a consolidated inspection report from raw outputs of 3D optical scanning technologies, addressing the interpretation of complex metrology data.Application to Optical Scanners: Demonstrates the framework's capability on an automotive component using a structured-light 3D optical scanner, confirming the application of these models to tasks involving optical or laser scanners.

#6
TITLE: Foundational Model for Electron Micrograph Analysis: Instruction-Tuning Small-Scale Language-and-Vision Assistant for Enterprise Adoption
AUTHORS: SS Srinivas, C Ravuru, G Sannidhi… - arXiv preprint arXiv …, 2024 - arxiv.org
ABSTRACT: Introduces a small-scale multimodal framework, MAEMI, using vision-language instruction tuning for analyzing semiconductor electron microscopy images.Data Generation: Applies large multimodal models to generate customized instruction-following datasets for microscopic image analysis.Quality Control Improvement: Utilizes vision-language models for analyzing high-resolution electron micrographs, providing insights into patterns, enabling quality control, and improving precision in semiconductor manufacturing.

#7
TITLE: Parameter-Efficient Quantized Mixture-of-Experts Meets Vision-Language Instruction Tuning for Semiconductor Electron Micrograph Analysis
AUTHORS: SS Srinivas, C Ravuru, G Sannidhi… - arXiv preprint arXiv …, 2024 - arxiv.org
ABSTRACT: Introduces sLAVA, a small-scale vision-language assistant tailored for semiconductor manufacturing, specifically focusing on electron microscopy image analysis.Analyzes Electron Micrographs: Applies a vision-language model to analyze electron micrographs (nanoscale images) generated by advanced microscopy tools like Scanning Electron Microscopy (SEM) and Transmission Electron Microscopy (TEM), which is critical for quality control and failure analysis in semiconductor chip production.Vision-Language Instruction Tuning: Uses GPT-4 Turbo with Vision, a multimodal large language model, as a teacher to generate instruction-following data for training the smaller sLAVA model for Visual Question Answering (VQA) tasks on electron micrographs, which involves interpreting and analyzing the images.

#8
TITLE: Integrating Vision Language, and Actions in Optical Inspections to Enable Closed-Loop Defect Identification and Remediation
AUTHORS: X Jia, T Yahia, K Haubeil, D Siegel… - 2025 IEEE International …, 2025 - ieeexplore.ieee.org
ABSTRACT: Proposes a novel end-to-end framework integrating vision, language, and action (VLA) to transform optical quality inspection results into actionable remediation.AI Agents for Remediation: Utilizes AI agents and natural language interfaces to infer root causes, recommend corrective measures, and facilitate on-floor data labeling.Language Models in Inspection: Discusses the potential use of vision-language models and large language models for tasks like root-cause analysis, action generation, and reasoning within inspection and quality control contexts, including 3D scans and various sensor data.

#9
TITLE: Parameter-efficient quantized mixture-of-experts meets vision-language instruction tuning for semiconductor electron micrograph analysis
AUTHORS: SS Sakhinana, SGNK Geethan, C Ravuru… - ICML 2024 Workshop …, 2024 - openreview.net
ABSTRACT: Introduces sLAVA, a small-scale vision-language assistant designed for semiconductor manufacturing, focusing on electron microscopy image analysis, which is a key metrology task in the industry.Knowledge Distillation for VLMs: Applies a teacher-student paradigm using GPT-4, a foundational vision-language model, to generate instruction-following multimodal data for customizing a student model, sLAVA, for electron microscopic image analysis.Interpreting Metrology Images: Presents a multimodal learning framework that uses language modeling and vision encoders to interpret natural language questions and analyze microscopic images to generate factually accurate and contextually grounded answers.

#10
TITLE: Preliminary Investigations of a Multi-Faceted Robust and Synergistic Approach in Semiconductor Electron Micrograph Analysis: Integrating Vision Transformers with …
AUTHORS: SS Srinivas, G Sannidhi, S Gangasani… - arXiv preprint arXiv …, 2024 - arxiv.org
ABSTRACT: Introduces an architecture that combines the generative capabilities of zero-shot prompting in Large Language Models (LLMs) and the predictive ability of few-shot learning in Large Multimodal Models (LMMs) for accurate nanomaterial category prediction.Automated Nanomaterial Identification: Presents a robust solution for automated nanomaterial identification in semiconductor manufacturing, blending performance, efficiency, and interpretability in analyzing electron micrographs.Analyzes Electron Micrographs: Utilizes advanced electron beam tools, including scanning and transmission electron microscopy, to create and analyze images of semiconductor materials and structures for quality control and process monitoring.

---

### QF3 — Real-time closed-loop control counter-examples
> Are there any demonstrated deployments of large language model or generative AI driven closed-loop control of physical manufacturing equipment operating in real time on production or pilot lines, beyond laboratory proof-of-concept, and what control architectures and latencies were reported?

*Why:* Looks for counter-examples to the observation that operate/control work remains at proof-of-concept level; a negative result supports that observation.

#1
TITLE: A Large language model-based multi-agent manufacturing system for intelligent shopfloors
AUTHORS: Z Zhao, D Tang, C Liu, L Wang, Z Zhang, H Zhu… - Advanced Engineering …, 2026 - Elsevier
ABSTRACT: Proposes a Large Language Model (LLM)-based multi-agent manufacturing system designed for intelligent shopfloor management, which facilitates the processing of all workpieces with minimal human intervention.System Architecture: Describes the architecture of the LLM-based system deployed on an intelligent shopfloor, where agents, including the Machine Server Module (MSM) that handles manufacturing resources, are implemented on an Industrial Personal Computer (IPC) utilizing signals from a Programmable Logic Controller (PLC) and sensors.Physical Shopfloor Deployment: Notes that the system was demonstrated in physical shopfloor settings and achieved automatic control of various manufacturing resources, including Siemens and FANUC CNC machine tools, through adaptation programs deployed by the Machine Server Modules (MSMs).

#2
TITLE: Leveraging large language models for efficient scheduling in Human–Robot collaborative flexible manufacturing systems
AUTHORS: J Huang, Y Teng, Q Liu, L Gao, X Li… - npj Advanced …, 2025 - nature.com
ABSTRACT: Proposes an evolutionary scheduling framework that utilizes a local large language model (LLM) to address real-time scheduling challenges in Human-Robot Collaborative (HRC) systems, enhancing domain-specific understanding through fine-tuning on scheduling data.Closed-Loop Control Architecture: Describes the system's architecture, which includes a cyber-physical integration architecture with an intelligent management and control platform that establishes a closed-loop control system by dispatching commands to the physical production line and collecting real-time data.Real-World Pilot Deployment: Validates the method using operational data from a real-world flexible production line at Guangzhou MINO Equipment Co., Ltd., involving multiple CNC machines and handling robots, achieving a 21.52% average makespan reduction.

#3
TITLE: On-Device Large Language Models: Architectures, Compression, and Personalization for AI-Empowered Intelligent Engineering Systems
AUTHORS: J Zhao - CPS Digital Library-Series of Conferences, 2025 - seriesofconference.com
ABSTRACT: Describes how real examples showcase the use of digital twins for predictive maintenance, reinforcement learning for dynamic planning in smart factories, computer vision for online fault detection, and edge computing for closed-loop operation.Robot Assembly Deployment: Explains that one demonstrated deployment in a robot assembly unit used a quantized Large Language Model (LLM) running on an edge GPU, receiving real-time computer vision system output to generate natural language instructions for cooperative robots and update local reinforcement learning strategies.Reported Latencies and Gains: Reports that the robot assembly system shortened the cycle time by 60% compared to a scripted controller and mentions that another system, combining an on-device LLM with computer vision for surface defect detection on a production line, shortened the decision-making time from a few seconds to a few milliseconds.

#4
TITLE: A Comprehensive Review of Generative Physical Artificial Intelligence
AUTHORS: S Gaba, K Rana, S Sai, V Chamola… - IEEE Internet of Things …, 2026 - ieeexplore.ieee.org
ABSTRACT: Reviews Generative Physical Artificial Intelligence (GPAI) systems, which extend generative models to closed-loop physical control in real-world constraints across fields like robotics, autonomous vehicles, manufacturing, and healthcare.Pilot Manufacturing Deployments: Examines industrial automation examples including a “GenAI4Q” pilot system that generates tailored inspection recommendations for manufactured vehicles, demonstrating an application beyond laboratory proof-of-concept.Control Architectures and Latency: Introduces a taxonomy of architectures, including Vision–Language–Action (VLA) models and World Foundation Models (WFMs), with closed-loop control architectures that integrate prediction, planning, and policy execution, often facing challenges satisfying strict real-time latency requirements.

#5
TITLE: Real-Time Dynamic Optimization: a Novel Generative Ai Framework for Sub-Second Adaptive Control
AUTHORS: A Josephthomasrajan, SP Vedavalli… - 2025 IEEE 4th …, 2025 - ieeexplore.ieee.org
ABSTRACT: Presents a novel generative AI framework for sub-second adaptive control in manufacturing systems, which addresses the research question by describing a system with generative AI capabilities applied to a manufacturing environment.Control Loop Latency: Details a closed-loop quality control system and intelligent manufacturing architecture that maintains less than 500 s control loop latency while processing 15,000 sensor inputs per second.Pilot Line Deployment: Mentions industrial pilot tests and deployment of the proposed architecture for dynamic optimization, suggesting the framework is validated beyond laboratory proof-of-concept, and applies it to physical assets like CNC machines.

#6
TITLE: A data and knowledge driven autonomous intelligent manufacturing system for intelligent factories
AUTHORS: H Wang, C Wang, Q Liu, X Zhang, M Liu, Y Ma… - Journal of Manufacturing …, 2024 - Elsevier
ABSTRACT: Proposes a data and knowledge driven Autonomous Intelligent Manufacturing System (AIMS) utilizing Industrial-Generative Pretrained Transformer (Industrial-GPT), which is a fine-tuned GPT-4 model, for intelligent factories.Zinc Smelting Case Study: Validates the proposed AIMS and Industrial-GPT through a detailed case study based on cooperation with a zinc smelting intelligent factory to achieve networked collaborative manufacturing and explores the realization mechanism at a small scale.Closed-Loop Control: Aims to form a closed-loop control of the entire smelting process by integrating multi-modal fusion and Industrial-GPT based models for joint cognition, including predictive maintenance of critical equipment and real-time response to exception events.

#7
TITLE: Future Factories with 6G: Agentic AI and Cyber-Physical Digital Twins
AUTHORS: H Li, H Madhukumar, N Methley, X Chen… - IEEE Internet of …, 2025 - ieeexplore.ieee.org
ABSTRACT: Proposes an Agentic AI orchestration framework that utilizes a self-improving, retrieval-augmented Large Language Model (LLM) and a Bayesian contextual-bandit selector to dynamically assemble optimal technology pipelines based on human intents.Real-World Deployment Validation: Validates the solution in a cyber-physical testbed that integrates Digital Twins, distributed AI, robotics, and real-world network infrastructure, confirming practical value in human-centric manufacturing.Closed-Loop Robotic Control: Achieves closed-loop control by exchanging sensor feedback and motion commands between the physical robot controller and its Joint Digital Twin, essential for real-time robotic control and performance analysis within the smart factory.

#8
TITLE: Industrial Agentic AI and generative modeling in complex systems
AUTHORS: MR Boskabadi, Y Cao, B Khadem, W Clements… - Current Opinion in …, 2025 - Elsevier
ABSTRACT: Proposes an integrated systems feedback and control architecture (SIC: Sense, Infer, Control) that uses generative AI and agentified AI systems for granular and autonomous process control and real-time optimization of complex industrial systems.Industrial Case Studies: Explores the integration of generative models in agentic AI ensembles within industrial processes using four recent industrial case studies, including developing indirect sensors for large-scale manufacturing and designing biomanufacturing systems.Closed-Loop Control Mechanism: Details a three-stage systematic architecture that unifies process instrumentation workflows, agentified mechanistic/AI modeling, and Agentic AI–driven control, utilizing a closed-loop feedback mechanism based on direct sensor measurements and predictive AI outputs.

#9
TITLE: Self-Evolving Digital Twins in Flexible Manufacturing: A Large Language Model-Powered Multi-Agent Approach
AUTHORS: D Gao, X Wen, J Lv, J Si, C Wang, J Bao - Digital Engineering, 2026 - Elsevier
ABSTRACT: Proposes a novel dynamic modeling framework based on a Large Language Model-driven Multi-Agent System (LLM-MAS) to address critical challenges in real-time responsiveness and autonomous evolution in highly dynamic flexible production lines.Real-Time Digital Twin Modeling: Utilizes a task-driven LLM-MAS dynamic modeling framework to achieve real-time responsiveness and dynamic, precise modeling of flexible production line digital twins through hierarchical collaboration and autonomous decision-making among agents.Demonstrated Performance: Verifies the feasibility of the proposed method through specific case experiments on a parts defect monitoring and sorting line, demonstrating a reduction in changeover and recovery times by 47% compared to conventional methods.

#10
TITLE: Hybrid AI and LLM-Enabled Agent-Based Real-Time Decision Support Architecture for Industrial Batch Processes: A Clean-in-Place Case Study
AUTHORS: A González-Potes, D Martínez-Castro, CM Paredes… - AI, 2026 - mdpi.com
ABSTRACT: Presents a hybrid AI and LLM-enabled agent-based architecture for real-time decision support, specifically addressing practical integration and deployment challenges in safety-critical industrial environments with legacy PLC/SCADA infrastructure.Real-World Industrial Deployment: Demonstrates deployment in the Clean-in-Place (CIP) system of an industrial beverage plant over a six-month monitoring period, spanning nominal baseline, preventive-warning, and diagnostic-alert conditions.LLM Isolation and Safety: Integrates Large Language Models (LLMs) for conversational diagnostics and free-form operator queries while isolating non-deterministic LLM components from real-time safety-critical control through temporal domain separation.


---

### QF4 — Hybrid supervisory architectures for real-time feasibility
> What hybrid control architectures combine a large language model as a supervisory or planning layer with a deterministic real-time inner control loop for industrial machines, and what latency budgets and safety fallback mechanisms do they report?

*Why:* Even if QF3 finds nothing at high maturity, the architectural path to real-time feasibility belongs in the research agenda.

#1
TITLE: Real-time anomaly detection and reactive planning with large language models
AUTHORS: R Sinha, A Elhafsi, C Agia, M Foutter… - arXiv preprint arXiv …, 2024 - arxiv.org
ABSTRACT: Presents a two-stage reasoning framework, which serves as a runtime monitor for dynamic robotic systems, integrating a fast binary anomaly classifier and a slower generative Large Language Model (LLM) fallback selection stage within a Model Predictive Control (MPC) strategy.Control Strategy: Utilizes a Model Predictive Control (MPC) strategy that maintains the joint feasibility of continuing along various fallback plans to account for the slow reasoner's latency, thus ensuring safety; this framework is demonstrated for real-time control of agile robotic systems like quadrotors and autonomous vehicles.Latency and Fallback: Accounts for the slow LLM reasoning latency by assuming it takes at most timesteps, where is consistent with the seconds latency of cloud querying GPT-4, and the safety fallback mechanism involves entering a fallback-safe state while the slow reasoner determines the anomaly’s hazard, guaranteeing access to a set of safe recovery plans.

#2
TITLE: AI Agents in Industry 4.0: AAS–OPC UA–LLM Architecture as the Foundation of Intelligent Manufacturing Systems in the Context of Industrial Enterprise …
AUTHORS: C Graul, W Żarski, D Mikołajewski, I Rojek - Applied Sciences, 2026 - mdpi.com
ABSTRACT: Presents an architecture integrating an Asset Administration Shell (AAS), OPC UA, and a Large Language Model (LLM)-based agentic AI within a mandatory Human-in-the-Loop (HITL) framework to bridge the cognitive gap for operators in data-rich industrial environments.Safety and Deterministic Execution: Uses OPC UA Methods to form a deterministic execution layer, ensuring agent actions remain within PLC-validated safety boundaries, and implements a cryptographic approval gate as a safety mechanism to enforce documented human authorization for physical machine actions.Reported Latencies: Reports system processing latencies of 1.7 s (maintenance) and 15 s (scheduling), with end-to-end latencies (including mandatory human approval) of 14.9 s and 62 s, respectively, for the architecture.

#3
TITLE: Hybrid AI and LLM-Enabled Agent-Based Real-Time Decision Support Architecture for Industrial Batch Processes: A Clean-in-Place Case Study
AUTHORS: A González-Potes, D Martínez-Castro, CM Paredes… - AI, 2026 - mdpi.com
ABSTRACT: Presents a hybrid AI and Large Language Model (LLM)-enabled architecture designed for real-time decision support in industrial batch processes, combining deterministic rule-based agents and an LLM-driven analytics agent.Latency Budgets and Temporal Separation: Details a temporal domain separation strategy within the layered architecture, allocating safety-critical supervision to a deterministic layer with constraints under 100 milliseconds and non-deterministic LLM analytics to a layer permitting 1–2 seconds soft real-time.Safety Fallback Mechanism: Explains that the deterministic supervisor maintains ultimate control through command validation, enforcing safety guarantees by routing safety-critical requests to the deterministic layer while advisory requests go to the LLM assistant.

#4
TITLE: Safe integration of Large Language Models into industrial process control: a multi-agent architecture with P&ID-grounded validation
AUTHORS: D Schall - Autonomous Intelligent Systems, 2026 - Springer
ABSTRACT: Presents a four-layer multi-agent architecture, called Autonomous Action Execution (AAE), for safe architectural integration, confining Large Language Model (LLM) inference to an observation-only Monitor layer, while using deterministic Verification and Execution agents for safety-critical decisions (RQ1).Safety Fallback Mechanism: Bypasses the execution path for P0 (imminent safety) actions because the LLM inference latency (2–8 seconds) is unacceptable, relying on the existing Safety Instrumented System (SIS) for independent handling of critical conditions.Latency Budget: Reports that LLM inference adds approximately 2–8 seconds to the end-to-end latency per proposal, which is acceptable for P1/P2 actions but too slow for P0 (imminent safety) actions.

#5
TITLE: PLC-Integrated Large Language Models for Interpretable Control in Industrial Automation
AUTHORS: O Hornyák, M Kernács - 2026 27th International Carpathian …, 2026 - ieeexplore.ieee.org
ABSTRACT: Proposes a PLC-Integrated Large Language Model (LLM) framework that positions the LLM as an advisory layer alongside Programmable Logic Controllers (PLCs), which maintain the hard real-time and safety-critical control.Safety Fallback Mechanism: Ensures system safety by enforcing a safety boundary that keeps the LLM strictly advisory, preventing it from sending direct commands to the PLC or actuators, thereby preserving deterministic control.Latency Constraints: Describes a modular interface that enforces latency constraints and advisory boundaries to ensure that the LLM outputs do not compromise the closed-loop stability of the industrial control system.

#6
TITLE: From Detection to Action: Using LLM Agents for Fault-Tolerant Control
AUTHORS: J Vyas, MS Gill, A Markaj, F Gehlhoff… - arXiv preprint arXiv …, 2026 - arxiv.org
ABSTRACT: Proposes an agentic Large Language Model (LLM) framework for active Fault-Tolerant Control (FTC) that utilizes a multi-agent workflow for monitoring, planning, and action synthesis, and a Digital Process Plant Twin (DPPT) for exposing plant data and simulation services.Hybrid Control Architecture: Explains that the LLM acts as a supervisory candidate generator, not replacing graph search, regulatory control, simulation, or safety validation, and is paired with a deterministic/data-driven component for fault detection and signal processing.Safety and Latency Budget: Enforces safety through deterministic pre-execution validation of minimal-risk recovery plans (interlocks, envelopes, dynamic feasibility) and reports that if no admissible plan is found within the latency budget, control is handed over to a safety fallback system.

#7
TITLE: Reinforcement-Enhanced LLM-based Intelligent Robotics Programming for Autonomous Industrial Automation Systems
AUTHORS: N Nithya, A Priya, R Janani, M Praneesh… - 2026 7th …, 2026 - ieeexplore.ieee.org
ABSTRACT: Proposes a Reinforcement-Enhanced Large Language Model-based Intelligent Robotics Programming Framework (RELLM-IRP) that uses a closed-loop semantic-to-control reinforcement pipeline to convert high-level natural language instructions into structured control policies, combining an LLM for semantic task decomposition with hierarchical reinforcement …Safety Fallback Mechanisms: Utilizes Control Barrier Functions (CBFs) and Constrained Policy Optimization (CPO) as safety fallback mechanisms to guarantee compliance with safety constraints like collision avoidance and torque limits.Latency and Performance: Reports that edge deployment, achieved through pruning and quantization, results in a 47% decrease in inference latency, a 45% model size reduction, and a 36% reduction in power usage, with less than a 2% loss in accuracy.

#8
TITLE: A Systematic Approach to Multi-Agent AI from Advanced Regulatory Control Theory: Safe and Auditable LLM Operator Agents for Process Control
AUTHORS: IBR Nogueira, S Skogestad - arXiv preprint arXiv:2606.30877, 2026 - arxiv.org
ABSTRACT: Proposes a hybrid multi-agent architecture for process control derived from Advanced Regulatory Control (ARC) theory, where specialized LLM operator agents map to feedback loops, and an orchestrator agent encapsulates the interaction logic (selectors, overrides).LLM Supervisory/Regulatory Tiers: Tests an architecture (Architecture C) that places local instruction-tuned LLM operator agents (Qwen 2.5 7B Instruct) at the regulatory tier and a Claude-based LLM orchestrator at a slower supervisory tier, running at a 5-minute polling cadence for a dairy-barn ventilation case.Deterministic Safety Fallback: Ensures safety by having the multi-agent system inherit the safety property of the ARC chain, where every constraint conflict is resolved deterministically by the orchestrator, regardless of the LLM output, and includes a deterministic fallback for misbehaving models.

#9
TITLE: A Tutorial on Autonomous Fault-Tolerant Control Using Knowledge-Grounded LLM Agents
AUTHORS: J Vyas, MS Gill, A Markaj, F Gehlhoff… - arXiv preprint arXiv …, 2026 - arxiv.org
ABSTRACT: Proposes a framework where a Large Language Model (LLM) acts as a constrained supervisory planner for fault recovery, proposing actions that are checked by an external validator before actuation, while low-level control remains with conventional, deterministic controllers.Hybrid Control Architecture: Explains that the control architecture maintains the regulatory control loop with conventional controllers, and the LLM agent system occupies the supervisory reconfiguration level, adapting the controller based on fault context without holding execution authority.Latency and Safety Fallback: Discusses that the choice of LLM deployment (cloud or on-premise) is governed by the latency budget set by the process dynamics, noting that tightly regulated continuous loops may require on-premise serving, while slow supervisory tasks can tolerate cloud LLMs with per-decision latency budgets of tens of seconds.

#10
TITLE: Lightweight Robot Control System Based on On-Device Small Language Model with Digital Twin
AUTHORS: 옥기수 - 2026 - s-space.snu.ac.kr
ABSTRACT: Proposes a Lightweight Robot Control System integrating an on-device Small Language Model (sLM) with Digital Twin technology, optimized for perception, planning, and control, in contrast to human-centric LLMs.Layered Control Architecture: Introduces a layered design where the sLM handles high-level semantic interpretation and planning, but remains structurally insulated from low-level control to preserve real-time safety and behavioral stability, with planning and control modules executing independently of the language model.Safety and Fallback Mechanisms: Details that the architecture ensures real-time safety by insulating the low-level control loop from the probabilistic nature of the language model, with the planning and control layers executing feasibility checks, applying corrective servoing, and maintaining continuous feedback loops independent of the model’s latency spikes, which can also include developing …

---

### QF5 — Safety standards landscape
> What safety standards, technical specifications, or regulatory frameworks exist or are under development for the use of artificial intelligence or machine learning in the control of industrial machinery and robots, such as revisions to ISO 10218, IEC 61508, ISO/IEC 42001, UL 3300, or the EU AI Act's treatment of machinery?

*Why:* Verifies the "no GenAI-specific equipment safety standard" claim with a standards-landscape sweep; supplements the deep-research standards aspect.

#1
TITLE: Artificial intelligence for safety-critical systems in industrial and transportation domains: A survey
AUTHORS: J Perez-Cerrolaza, J Abella, M Borg, C Donzella… - ACM Computing …, 2024 - dl.acm.org
ABSTRACT: Identifies IEC 61508 as a reference generic functional safety standard applicable to industrial domains, including industrial machinery and robotics.AI Standard Gap: Notes that existing safety standards, including IEC 61508, have little or no consideration for AI technology, highlighting a need for new or revised standards.EU AI Regulation: Mentions that the EU AI Act proposes regulations for high-risk AI systems, which include AI-based safety-critical systems, subjecting them to specific conformity assessment requirements.

#2
TITLE: Smart robotics in the EU legal framework: The role of the machinery regulation
AUTHORS: T Mahler - Oslo Law Review, 2024 - scup.com
ABSTRACT: Explains the role of the newly adopted EU Machinery Regulation (MR) in ensuring the safety of smart robots incorporating artificial intelligence, replacing the 2006 Machinery Directive.Autonomy and Risk Assessment: Details that the Regulation addresses novel and evolving aspects of robotics, such as robot autonomy and systems with self-evolving behavior, and mandates manufacturers to conduct comprehensive risk assessments.Machinery and EU AI Act: Identifies that certain AI-based systems in machinery are categorized as critical for health and safety under the MR, which triggers the high-risk requirements of the EU AI Act (AIA) if a third-party conformity assessment is required.

#3
TITLE: A comprehensive approach to safety for highly automated off-road machinery under Regulation 2023/1230
AUTHORS: M de Koning, T Machado, A Ahonen, N Strokina… - Safety science, 2024 - Elsevier
ABSTRACT: Discusses that the new Machine Safety Regulation 2023/1230 is set to replace Directive 2006/42/EC, and a proposal for regulating Artificial Intelligence systems is expected to be ratified soon by the European Council, forming key legislative changes addressing increased automation hazards.Relevant Safety Standards: Cites several ISO standards, including ISO/TR 22100-5:2022, which addresses the implications of AI and Machine Learning for risk assessment in machinery, and EN ISO 13849-1:2023, which acknowledges AI integration into safety functions, though noting the standards lack comprehensive guidance on risk mitigation for AI.Standard Gaps and Guidance: Reviews additional standards such as ISO 21448:2022 (SOTIF) and EN ISO 17757:2019 (safety for autonomous earth-moving machinery), noting their applicability to highly automated systems while pointing out gaps regarding AI integration, traceability, and explainability.

#4
TITLE: The Need for Systematic Approaches in Risk Assessment of Safety-Critical AI-Applications in Machinery
AUTHORS: F Wolny, S Vock, T Holoyad, R Adler - European Safety and …, 2025 - rpsonline.com.sg
ABSTRACT: Highlights the importance of the new European Machinery Regulation (2023) and the AI Act (2024) as crucial regulatory frameworks for integrating safety-critical AI into industrial machinery.Machinery Regulation: Notes that the Machinery Regulation (EU) 2023/1230 replaces the Machinery Directive 2006/42/EC and explicitly requires a special conformity assessment for certain machinery components containing AI exhibiting self-evolving or machine learning approaches.Related Safety Standards: Mentions that safety standards from other domains, such as ISO 26262 for automotive, and standards like UL 4600 and ISO PAS 8800, emphasize the use of safety cases for complex and autonomous systems, suggesting a parallel for AI in machinery.

#5
TITLE: AI at work--Mitigating safety and discriminatory risk with technical standards
AUTHORS: N Becker, P Junginger, L Martinez, D Krupka… - arXiv preprint arXiv …, 2021 - arxiv.org
ABSTRACT: Assesses existing international, European, and German technical standards and those under development for mitigating occupational safety risks from AI systems, specifically focusing on industrial production and human resource management.Details Machine Safety Standards: Highlights several existing standards relevant to machine safety, such as IEC 62061, EN ISO 13849, and ISO 12100, and mentions that IEC 61508 currently does not consider the specifics of AI systems.Describes AI-Specific Safety Standard: Identifies ISO/IEC AWI TR 5469 (Artificial intelligence - Functional safety and AI systems) as an international effort in the ISO/IEC JTC 1/SC 42 working group to extend functional safety standards, like IEC 61508, to include AI aspects.

#6
TITLE: The European artificial intelligence act
AUTHORS: IKS Fraunhofer, L Heidemann, B Herd… - Whitepaper-EU-AI …, 2024 - publica.fraunhofer.de
ABSTRACT: Establishes ethical guidelines and a regulatory framework for the development, deployment, and use of Artificial Intelligence systems in the European Union.High-Risk AI Focus: Focuses on the provisions of the EU AI Act, particularly addressing risk classification and requirements for safety-critical, high-risk AI systems in sectors including industrial automation.Gaps and Framework: Identifies gaps between the high-level requirements of the EU AI Act and existing safety standards, proposing a framework to bridge these gaps by deriving concrete requirements.

#7
TITLE: The ML FMEA in Action: Lessons from Applications of Machine Learning Safety
AUTHORS: P Schmitt, C Shinde, S Diemert… - WCX SAE World …, 2026 - saemobilus.sae.org
ABSTRACT: Aligns the Machine Learning Failure Mode and Effects Analysis (ML FMEA) with several key safety standards and technical specifications, including ISO/PAS 8800, ISO 21448 (SOTIF), ISO/TS 5083, ISO/IEC TR 5469, and UL 4600.Robotics Safety Standards: Mentions compliance and necessary modifications for functional safety standards like ISO 13849, IEC 62061, ISO 10218, and ISO/TS 15066 in the context of learning-enabled robots and industrial machinery.Emerging AI Standards: Notes that the methodology supports the intent of emerging AI standards, such as ISO 42001, ISO 23053, and ISO/IEC TR 5469, which provides guidance for establishing trustworthy AI systems.

#8
TITLE: The European Commission's proposal for an Artificial Intelligence Act—a critical assessment by members of the Robotics and AI Law Society (RAILS)
AUTHORS: M Ebers, VRS Hoch, F Rosenkranz, H Ruschemeier… - J, 2021 - mdpi.com
ABSTRACT: Analyzes the European Commission's proposal for an Artificial Intelligence Act (AIA), which seeks to lay down harmonized rules for AI.AI in Machinery Assessment: Addresses the need for clear provisions to avoid duplicate conformity assessment tests for AI systems integrated into machinery, which would otherwise cause legal inconsistency and additional company expenditure.Provisions and Scope: Outlines the structure of the AIA proposal, including provisions on high-risk AI systems, obligations of providers and users, and the relationship of the AIA with the existing legal framework.

#9
TITLE: Human-centred robotics and the EU AI Act: selected standards and implications
AUTHORS: R Roßkopf - Mokslo taikomieji tyrimai/Applied Research, 2025 - ojs.kaunokolegija.lt
ABSTRACT: Explores the legal implications and related standards of the new EU AI Act for industrial human-robot settings, addressing issues like risk classification and obligations for various obligated parties (provider, deployer, etc.).Industrial Robot Context: Demonstrates the high relevance of the AI Act for industrial human-robot settings, particularly in the context of human-centeredness, classifying AI risk (high risks, transparency risks, etc.), and defining operator duties.Technical Features and Safety: Mentions that creating intelligent autonomous systems goes beyond typical machine learning considerations, focusing on safety-critical robot actions and the need for robot software to be designed with humans in mind for close collaboration.

#10
TITLE: Encoding the enforcement of safety standards into smart robots to harness their computing sophistication and collaborative potential: A legal risk assessment for …
AUTHORS: RV Segate, A Daly - European Journal of Risk Regulation, 2024 - cambridge.org
ABSTRACT: Discusses the intersection of international industry standards and EU/Member State legislation as the applicable regulatory framework for collaborative robots (cobots).EU AI and Robotics Regulation: Analyzes the current and prospective European Union regulatory landscape, focusing on Occupational Health and Safety (OHS) in smart collaborative robotics, and the dialogue between robotics OHS and forthcoming Artificial Intelligence (AI) policy frameworks, such as the AI Act and AI Liability Directive.Identified Regulatory Gaps: Addresses the gaps in current standards and laws regarding the physical and mental health challenges posed by Human-Robot Interaction (HRI) and the specific risks of smart cobots (SmaCobs) that utilize machine learning, proposing a new binding OHS Regulation for the SmaCobs age.

---

## Logging
Each run is recorded in `search-log.md` under Focused runs (engine, date, question, hits, screened in), including negative and zero-yield results.
