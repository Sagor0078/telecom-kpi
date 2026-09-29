# P1 Research brief and manuscript plan

**Working title:** Trustworthy Computational Intelligence for Autonomous Telecom Network Management: A Comprehensive Review  
**Article type:** Review / survey  
**Target:** IEEE Open Journal of the Communications Society (OJ-COMS)  
**Prepared:** 27 September 2026

## Purpose and positioning

Develop a critical, reproducible review of how computational intelligence supports autonomous telecom network management and how the trustworthiness of those decisions is demonstrated. The central question is: **What evidence is needed before an intelligent network-management system can be trusted to act autonomously?**

OJ-COMS is a suitable target because its stated scope includes network and service management, machine learning for communications, reliability, and security, and it explicitly considers surveys [1, 2]. Acceptance will depend on the quality and distinctiveness of the synthesis.

This is a research proposal and writing plan. The proposed taxonomy, research questions, and abstract are starting points; no systematic search, screened-paper count, or literature-wide finding is claimed here.

## Proposed contribution

Organize the review around the relationship between management tasks, intelligence methods, trust requirements, and evaluation evidence. A useful contribution would be an evidence map showing which trust claims have only conceptual support, which have been evaluated in simulation, and which have been demonstrated in operational settings.

Before claiming novelty, compare recent surveys across the same dimensions: network domains, management tasks, method families, trust properties, standards coverage, evaluation metrics, and reproducibility. Establish whether this combination adds analytical value beyond existing AI-for-networking and trustworthy-AI surveys. Avoid a “first comprehensive review” claim unless the literature search supports it.

Proposed deliverables are:

1. A taxonomy linking network-management tasks and computational-intelligence methods to trust requirements.
2. A critical comparison of evaluation methods and the strength of supporting evidence.
3. A mapping from trust controls to stages of an autonomous management loop.
4. A research agenda derived from documented evidence gaps and operational trade-offs.

## Scope and boundaries

Cover radio access, transport, core, edge/cloud, and cross-domain orchestration where studies directly address network management. Include fault detection and diagnosis, root-cause analysis, self-healing, resource allocation, traffic engineering, configuration, energy optimization, and service or slice assurance.

Define computational intelligence explicitly. The proposed scope includes neural learning, reinforcement learning, fuzzy systems, evolutionary and swarm optimization, and hybrid approaches. Bayesian methods, causal models, graph learning, and foundation models can be included where they support the management problem or trust analysis. Do not let the title imply a review restricted to deep learning.

Include LLM-based intent translation and agentic management as an emerging category when papers evaluate or specify network-management actions. Separate advisory systems from systems authorized to execute changes. Exclude generic AI ethics essays without a telecom-management connection and physical-layer studies with no management contribution. Use foundational non-telecom methods only to explain concepts, rather than counting them as telecom deployment evidence.

## Research questions

- **RQ1:** Which management tasks and autonomy settings are addressed by each method family?
- **RQ2:** How do studies define and measure reliability, uncertainty, safety, robustness, explanation, privacy, fairness, and accountability?
- **RQ3:** How do trust mechanisms influence service quality, operational cost, latency, energy use, and automation effectiveness?
- **RQ4:** What evidence supports the transfer from offline predictions or simulations to closed-loop network operation?
- **RQ5:** How are monitoring, human intervention, rollback, and coordination between controllers handled?
- **RQ6:** Which gaps remain after accounting for study quality, reproducibility, and deployment realism?

## Proposed abstract

Autonomous telecom network management requires intelligent systems that can diagnose network conditions, select corrective actions, and adapt to changing service requirements. Predictive accuracy alone does not establish whether these systems can operate reliably under distribution shift, incomplete telemetry, adversarial conditions, and operational constraints. This review will examine computational-intelligence methods for autonomous network management through a trustworthiness perspective. It will organize the literature by management task, network domain, intelligence paradigm, trust requirement, and evaluation setting. Particular attention will be given to uncertainty estimation, explainability, robustness, privacy, safety constraints, and human oversight across the closed-loop management lifecycle. The review will compare the evidence used to support trust claims, distinguishing conceptual proposals, offline evaluations, simulations, testbeds, and operational deployments. It will also examine relationships with network-automation architectures and identify trade-offs between trust mechanisms and communication-system objectives such as service quality, resource efficiency, and response time. The intended outcome is an evidence-based taxonomy, an evaluation framework, and a research agenda for developing and assessing trustworthy autonomous telecom management systems.

*Convert this proposal abstract to completed-study language only after the search and synthesis are complete. Add actual findings and verified corpus details at that stage.*

**Suggested keywords:** autonomous networks; computational intelligence; trustworthy artificial intelligence; network management; closed-loop automation; uncertainty quantification; explainable AI; safe reinforcement learning.

## Manuscript structure

| Section | Main purpose | Required evidence or output |
|---|---|---|
| 1 Introduction | Establish the operational problem, scope, and contribution | Concrete telecom management examples and comparison with prior reviews |
| 2 Review methodology | Make study selection reproducible | Databases, exact searches, dates, eligibility rules, screening flow |
| 3 Foundations and architectures | Define autonomy, computational intelligence, and trust | Consistent terminology and standards context |
| 4 Taxonomy | Link tasks, methods, trust requirements, and evidence | Taxonomy figure and coding definitions |
| 5 Intelligence methods | Compare method families for management tasks | Strengths, limitations, assumptions, and trust mechanisms |
| 6 Trust across the control loop | Analyze observation, decision, action, and feedback | Safety controls, monitoring, human oversight, and rollback |
| 7 Evaluation and evidence | Assess metrics, benchmarks, and deployment maturity | Evidence matrix and reproducibility analysis |
| 8 Open challenges | Derive research priorities from reviewed evidence | Specific gaps with evaluation proposals |
| 9 Conclusion | Answer the research questions | Findings proportional to the evidence |

Aim initially for about 22–25 formatted pages including references, as an editorial planning target rather than a journal limit. Expand if the evidence warrants it; avoid sacrificing technical depth to reach an arbitrary length.

## Proposed trust and evaluation matrix

The following is an author-designed extraction framework, informed by NIST's trustworthiness characteristics [3]. It is not a validated scoring standard. Do not collapse its dimensions into a single trust score without justified weights and sensitivity analysis.

| Dimension | Telecom question | Candidate measurements |
|---|---|---|
| Reliability and uncertainty | Does the model know when its recommendation may be wrong? | Calibration error, Brier score, coverage, risk versus abstention |
| Robustness | Does performance survive changing loads, failures, and attacks? | Degradation under documented shifts; recovery time |
| Explainability | Can operators understand and use the explanation? | Fidelity, stability, operator task accuracy and completion time |
| Safety | Can an automated action violate service constraints? | Constraint-violation rate, outage duration, unsafe-action frequency |
| Privacy and security | Can telemetry or model interfaces expose sensitive data or be manipulated? | Explicit threat models, attack success, privacy budget where applicable |
| Fairness | Are users, regions, or slices disadvantaged under comparable conditions? | Group service-level violations and allocation disparities |
| Accountability and oversight | Can decisions be traced, challenged, and reversed? | Audit completeness, escalation rate, rollback success and latency |
| Operational efficiency | Is the mechanism practical within the control interval? | Inference latency, memory, energy, signaling overhead |

Report uncertainty and experimental conditions alongside metrics. For privacy, a federated architecture alone is not a privacy guarantee. For explanations, visual plausibility is not evidence of causal validity. For uncertainty, calibration on one dataset does not establish validity after distribution shift.

## Architecture and standards context

Use ETSI ZSM to frame closed-loop governance and cross-domain automation, and ETSI ENI to frame context-aware intelligence. ETSI's ZSM description explicitly discusses coordination, delegation, and escalation between closed loops [4]. Connect these mechanisms to the review's questions about conflicting controllers, human intervention, and operational safety.

Extend the standards search to O-RAN management and RIC architecture, 3GPP management analytics, ITU-T ML architecture, and TM Forum autonomy terminology. Verify and record exact document versions before making conformance claims. Distinguish specifications from research proposals and proof-of-concept demonstrations. NIST AI RMF is a general risk framework, not telecom certification [3].

## Planned figures and tables

- Figure 1: Management loop from telemetry through inference and action to feedback, with assurance controls at each stage.
- Figure 2: Taxonomy linking management tasks, method families, trust dimensions, and evaluation settings.
- Figure 3: Search and screening flow populated only with actual counts.
- Figure 4: Evidence-gap map generated from the coded literature.
- Table 1: Comparison with the closest existing surveys.
- Table 2: Included-study matrix with consistent extraction fields.
- Table 3: Trust metrics, assumptions, and limitations.
- Table 4: Datasets and testbeds, including access and licensing constraints.
- Table 5: Standards mapping and supported architectural functions.

## Candidate research directions to test against the literature

Investigate whether credible gaps exist in uncertainty-aware action selection, safe adaptation under changing traffic, coordination among independently trained controllers, explanation usefulness for operators, privacy across administrative domains, and reproducible evaluation of agentic management. For each supported gap, state the operational failure, limitations of current evidence, and a concrete evaluation design.

For example, an uncertainty-aware self-healing study could evaluate whether deferring uncertain actions reduces service-level violations under unseen faults, while measuring the resulting human workload and recovery delay. This is a proposed research question, not an established result.

## Completion sequence

1. Finalize scope and pilot the search against known relevant studies.
2. Screen records and build the prior-survey comparison before fixing novelty claims.
3. Extract and quality-assess eligible studies.
4. Refine the taxonomy and produce evidence tables.
5. Write the synthesis around the research questions rather than one paragraph per paper.
6. Refresh the search, verify references, and prepare the journal files.

## Sources

[1] IEEE Communications Society. OJ-COMS journal overview. https://www.comsoc.org/publications/journals/ieee-ojcoms

[2] IEEE Communications Society. OJ-COMS policies and guidelines. https://www.comsoc.org/publications/journals/ieee-ojcoms/policies-guidelines

[3] NIST. Artificial Intelligence Risk Management Framework AI RMF 1.0, 2023. https://doi.org/10.6028/NIST.AI.100-1

[4] ETSI. ETSI releases specifications boosting trustful end-to-end network and service automation, 10 September 2021. https://www.etsi.org/newsroom/press-releases/1968-2021-09-etsi-releases-specifications-boosting-trustful-end-to-end-network-and-service-automation/

[5] ETSI. Experiential Networked Intelligence technical group. https://www.etsi.org/technical-groups/eni/

These are starting sources for framing the paper, not a completed scholarly bibliography. Journal guidance was checked on 27 September 2026.
