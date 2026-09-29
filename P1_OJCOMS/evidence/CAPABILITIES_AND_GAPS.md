# P1 comparison of dataset capabilities and evidence gaps

## Main finding

The collected studies support a review organized around **what a dataset allows an author to demonstrate**. Prediction, diagnosis, action selection, and safe closed-loop operation require different evidence. This is a synthesis of the current 12-study collection, not a claim about all telecom literature.

## Comparison by management objective

| Objective | Relevant resources | Evidence they can support | Additional evidence required |
|---|---|---|---|
| Detect and diagnose faults | D01 TelecomTS | Labeled detection and anomaly-type prediction | Independent incident validation and outcomes of corrective actions |
| Explain RAN decisions | D03 EXPLORA | Relationships among observed state, actions, explanations and KPIs | Operator comprehension, decision quality and explanation failure studies |
| Generalize network models | D04 RouteNet-Fermi | Held-out topology, configuration and traffic evaluation | Transfer across independently collected operational networks |
| Enforce service constraints | D05 SafeSlice workloads; D06 OnSlicing experience | Simulation or testbed analysis of management actions | Reusable action histories, intervention protocols and deployment-shift tests |
| Forecast demand under heterogeneity | D08 DeepCog; D09 Barcelona LTE; D10–D12 matrices | Forecast error and decision-oriented cost or routing analysis | Independent calibration checks, operational incident outcomes and newer domains |
| Detect attacks | D13 5G-NIDD | Detection under labeled attack conditions | Unseen-threat testing and measured service recovery after mitigation |
| Audit agentic control | D02 reused in P11 | Trace-based checks of contracts and assurance mechanisms | Action-dependent environment response and separately measured live execution |

Evidence is linked through study IDs in [the paper collection](PAPER_COLLECTION.md) and resource IDs in [the catalogue](DATASET_CATALOGUE.md). The last column is a reviewer recommendation; it is not a claim that those evaluations never exist elsewhere.

## Findings that can be used in the review

**Separate physical observations from synthetic labels.** TelecomTS combines physical measurement and jamming with curated synthetic faults. Consequently, report performance by anomaly origin before interpreting a pooled score as real-fault generalization. Its diagnosis benchmark is anomaly-class identification; it does not itself establish an intervention-based causal explanation. [P01, sections 3.2 and 4.3](https://arxiv.org/html/2510.06063v1)

**Distinguish data reuse from independent validation.** P03, P10 and P11 connect to D02. Their results broaden the set of methods assessed on ColO-RAN, but they do not constitute three independent operator datasets. EXPLORA also uses Colosseum; sharing infrastructure does not prove identical samples, so record exact experiment provenance. [ColO-RAN release](https://github.com/wineslab/colosseum-oran-coloran-dataset), [P10](https://arxiv.org/html/2607.21665v1), [P11](https://arxiv.org/html/2608.21049v1), [P02](https://arxiv.org/abs/2310.13667)

**Trace realism and controller realism are different.** SafeSlice imports measured VR traffic into a simulation. OnSlicing transforms Telecom Italia traffic to drive its testbed applications. Preserve both the original trace provenance and the transformation; do not label all resulting experiments as operational-network deployments. [P05, Table I and section IV](https://arxiv.org/html/2503.12753v1), [P06, section 7.1](https://arxiv.org/pdf/2111.01616v1)

**Availability has several levels.** An author repository, a provider catalogue, a referenced archive, and a paper-only data description are different access outcomes. DeepCog describes operational measurements, while a public release was not located during this pass. The original host index for Abilene was reachable; the exact CERNET copy used by P09 remains unresolved. These are bounded verification results, not assertions that unpublished resources cannot be obtained. [P07, section V](https://dspace.networks.imdea.org/handle/20.500.12761/770), [Abilene host](https://www.cs.utexas.edu/~yzhang/research/AbileneTM/), [P09](https://arxiv.org/html/2602.11759v1)

**Distributed learning does not establish privacy protection by itself.** P08 studies federated forecasting using LTE measurements. P10 adds interpretable constrained models. For P1, record data locality separately from attack-tested privacy or a formal privacy guarantee; neither the word “federated” nor a dataset partition supplies that evidence. [P08](https://arxiv.org/pdf/2211.15220), [P10](https://arxiv.org/html/2607.21665v1)

**Security classification does not establish autonomous recovery.** The 5G-NIDD resources support intrusion-detection analysis. To assess self-healing, additional records would need to connect an identified incident to a corrective action and the resulting service state. [P12](https://arxiv.org/pdf/2212.01298), [author dataset release](https://github.com/yushan1986/5g-nidd)

## Extraction issues requiring resolution before quantitative synthesis

1. **P01 version alignment:** the examined v1 paper reports raw observations, while the current release card reports windowed rows. These are different units. Match paper version, dataset revision and window construction before quoting sample counts.
2. **P09 time granularity:** sections III-A and V-A give inconsistent Abilene/GEANT intervals. Do not silently select one.
3. **P09 calibration procedure:** section IV-D mentions training data, validation data and test outcomes in its calibration description. Determine which labels are available at each step before assessing leakage. The text alone does not prove that the implemented pipeline leaks.
4. **P11 implementation boundary:** section V-D describes core modules without an LLM and then a non-real-time Llama 2 path. The experiments need to be separated explicitly. A trace replay with fixed recorded states also needs a justified response model before attributing network outcomes to alternative actions.
5. **D07 spatial unit:** provider data are geographically aggregated. P06's workload description must not be copied as proof that the raw data supply individual base-station control measurements.
6. **Licenses:** the article, repository code and dataset can have different terms. Unknown dataset licensing remains unknown even if an associated paper is open access.

These issues are logged to improve extraction accuracy; they are not misconduct findings.

## Candidate contribution for P1

Build a task-by-evidence matrix linking each trust claim to its necessary observations:

- Predictive reliability: targets, chronology, calibration protocol and shift conditions.
- Diagnostic explanation: known fault mechanism, explanation evaluation and independent validation.
- Action safety: state/action/outcome histories, explicit constraints, fallback and failure accounting.
- Privacy: threat model, protected unit, attack tests or formal guarantee.
- Fairness: justified groups, service obligations and disparity measures.
- Accountability: provenance, decision logs, override and rollback outcomes.

Use three distinct codes: **documented**, **not found in inspected evidence**, and **not applicable**. “Not found” must never be interpreted as a definitive absence without a complete full-text assessment.

## Prior-survey positioning

R01 already addresses O-RAN XAI architecture and metrics; R02 addresses explainable network traffic analysis; R03 and R04 cover LLM-based management. P1 should therefore test the novelty of its evidence-based comparison across method families and management stages. A broader title alone is not a contribution. Full-text comparison of these surveys remains necessary before a final novelty claim.

## Remaining coverage work

The current collection is intentionally a starting evidence base. A submission-ready comprehensive review still needs database-native searches with exported result sets, systematic backward/forward citation chasing, broader fuzzy/evolutionary/swarm coverage, energy and core/transport management, operator-centered evaluations, and independent screening or an explicitly documented single-reviewer process. The present evidence cannot support a field-wide percentage of studies lacking any trust property.

