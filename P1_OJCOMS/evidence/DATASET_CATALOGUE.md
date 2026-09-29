# P1 dataset catalogue

Derived only from included studies P01–P12. Thirteen entries include datasets, dataset suites, workload inputs, and an unreleased experimental experience resource. They are **not 13 independent benchmarks**: ColO-RAN is reused across studies, EXPLORA shares the Colosseum ecosystem, and OnSlicing's input traces differ from its generated experience.

All access checks are dated 27 September 2026. Public landing pages are distinguished from tested downloads. Raw dataset archives were not downloaded or executed. Capabilities and limits are reviewer assessments grounded in the cited schema and study methods, not newly measured results.

| ID | Resource | Included studies | Origin |
|---|---|---|---|
| D01 | TelecomTS | P01 | Lab 5G measurements plus controlled jamming and synthetic faults |
| D02 | ColO-RAN Rome static-medium | P03, P10, P11 | SDR hardware-in-the-loop wireless emulation |
| D03 | EXPLORA experiment artifacts | P02 | Colosseum O-RAN control experiments |
| D04 | RouteNet-Fermi experiment datasets | P04 | Simulation suites plus testbed and real-trace evaluations |
| D05 | Cloud VR gaming traffic used by SafeSlice | P05 | Measured cloud/local VR traffic; input to a slicing simulation |
| D06 | OnSlicing generated testbed experience | P06 | Testbed/emulation with transformed external demand traces |
| D07 | Telecom Italia Trentino activity traces | P06 | Aggregated operator activity measurements |
| D08 | DeepCog operator service-demand measurements | P07 | Operational mobile-network measurements |
| D09 | Barcelona LTE PDCCH measurements | P08 | Measurements from three base stations |
| D10 | Abilene demand matrices | P09 | Historical backbone demand matrices |
| D11 | GEANT demand matrices | P09 | Historical backbone demand matrices |
| D12 | CERNET demand matrices | P09 | Demand-matrix measurements reported by study |
| D13 | 5G-NIDD | P12 | Functional 5G test-network traffic with scripted attacks |

## D01 TelecomTS

- Studies: P01.
- Contents: 18 KPI channels; anomaly types and intervals; contextual labels and Q&A.
- Tasks: Detection; diagnosis; forecasting; language grounding.
- Access: [Resource link](https://huggingface.co/datasets/AliMaatouk/TelecomTS). Dataset card and viewer verified; bytes not downloaded.
- License evidence: MIT declared on dataset card.
- Capability: Offline labels support calibration studies; separate physical and synthetic faults.
- Limit: No verified remediation trajectories; synthetic class labels are not causal ground truth.
- Split/version check: One train split displayed; create leakage-safe splits by original run before windows.
- Evidence: [source](https://arxiv.org/html/2510.06063v1); P01 sections 3–4; dataset card.

## D02 ColO-RAN Rome static-medium

- Studies: P03, P10, P11.
- Contents: Per-user/slice KPMs; scheduler and allocation configurations.
- Tasks: Slicing; assurance; policy-shift evaluation.
- Access: [Resource link](https://github.com/wineslab/colosseum-oran-coloran-dataset). Public repository and experiment folders verified; bytes not downloaded.
- License evidence: GPL-3.0 at repository level; inspect file-specific terms before reuse.
- Capability: Scheduler and base-station partitions support controlled generalization tests.
- Limit: Static users; no demonstrated multi-operator deployment coverage.
- Split/version check: Split by experiment/configuration; repeated windows are not independent networks.
- Evidence: [source](https://github.com/wineslab/colosseum-oran-coloran-dataset); README Experiment setup and Training configurations.

## D03 EXPLORA experiment artifacts

- Studies: P02.
- Contents: Data and analysis scripts for DRL explanations and action steering.
- Tasks: Explainability; management-action analysis.
- Access: [Resource link](https://github.com/wineslab/explora). Author repository data directory verified; scripts not run.
- License evidence: GPL-3.0 declared on repository.
- Capability: Compare explanations with controller actions and KPIs.
- Limit: No verified operator-study labels; not independent infrastructure from Colosseum.
- Split/version check: Retain controller and experiment identifiers when comparing explanations.
- Evidence: [source](https://github.com/wineslab/explora); P02 sections 5–6; repository Structure.

## D04 RouteNet-Fermi experiment datasets

- Studies: P04.
- Contents: Topology; routing; queue/traffic configurations; delay, jitter and loss targets.
- Tasks: Network modeling; topology and traffic generalization.
- Access: [Resource link](https://github.com/BNN-UPC/RouteNet-Fermi). Official experiment/download instructions verified; archives not fetched.
- License evidence: Code license present; separate dataset terms not verified.
- Capability: Designed configurations permit held-out topology and load tests.
- Limit: Keep simulated performance labels separate from physical measurements.
- Split/version check: Pin each experiment's dataset; do not substitute older RouteNet releases.
- Evidence: [source](https://github.com/BNN-UPC/RouteNet-Fermi); P04 evaluation; repository experiment directories.

## D05 Cloud VR gaming traffic used by SafeSlice

- Studies: P05.
- Contents: Traffic timing and sizes; measured application behavior.
- Tasks: Realistic workload generation for SLA tests.
- Access: [Resource link](https://www.kaggle.com/szhao2020/vr-gaming-network-traffic). Original release URL traced through S01 reference 16; endpoint not verified.
- License evidence: Not verified for dataset; paper license does not establish data license.
- Capability: Measured workload challenges a simulated controller.
- Limit: Traffic traces alone do not contain SafeSlice actions or safety outcomes.
- Split/version check: Preserve application/session grouping; document conversion to simulated traffic.
- Evidence: [source](https://arxiv.org/pdf/2109.10114); P05 Table I and reference 12; S01 reference 16.

## D06 OnSlicing generated testbed experience

- Studies: P06.
- Contents: State, action, reward and cost transitions described by study.
- Tasks: Cross-domain control; fallback and SLA analysis.
- Access: Experiment described; standalone transition-log release not located.
- License evidence: Not verified.
- Capability: Study evaluates management actions and service constraints.
- Limit: Cannot assume reusable transition logs are publicly downloadable.
- Split/version check: Reproduction requires transformation and testbed configuration, not only source traffic.
- Evidence: [source](https://arxiv.org/pdf/2111.01616v1); P06 sections 6 and 7.1.

## D07 Telecom Italia Trentino activity traces

- Studies: P06.
- Contents: Call, SMS and Internet activity in spatial cells and time bins.
- Tasks: Traffic workload inputs.
- Access: [Resource link](https://theodi.fbk.eu/openbigdata/). Provider catalogue verified; original archive endpoint not tested.
- License evidence: ODbL 1.0 listed by provider.
- Capability: Geographic/temporal heterogeneity supports workload variation.
- Limit: Activity aggregates are not fault labels, exact base-station KPIs or action logs.
- Split/version check: P06 scales demand and samples arrivals; preserve this derivation in comparisons.
- Evidence: [source](https://theodi.fbk.eu/openbigdata/); P06 section 7.1; provider Telecommunications SMS Call Internet TN.

## D08 DeepCog operator service-demand measurements

- Studies: P07.
- Contents: Service demand aggregated by antenna sector every five minutes.
- Tasks: Cost-aware capacity forecasting.
- Access: Paper describes data; public release not located.
- License evidence: Not verified; no open-data claim.
- Capability: Supports demand-versus-provisioning cost analysis.
- Limit: Access limits reproduction; real source data do not imply live autonomous actuation.
- Split/version check: Reported temporal split: two months training, two weeks validation, two weeks testing.
- Evidence: [source](https://dspace.networks.imdea.org/bitstream/handle/20.500.12761/770/bega_jsac19.pdf?isAllowed=y&sequence=1); P07 section V.

## D09 Barcelona LTE PDCCH measurements

- Studies: P08.
- Contents: Eleven traffic/radio features aggregated every two minutes.
- Tasks: Federated forecasting and non-IID comparison.
- Access: [Resource link](https://github.com/vperifan/Federated-Time-Series-Forecasting/tree/main/dataset). Author repository dataset directory verified; bytes not downloaded.
- License evidence: No explicit license verified in reviewed pages.
- Capability: Natural site partitions support distributed learning studies.
- Limit: LTE rather than 5G measurements; three measured clients do not establish large-scale federation.
- Split/version check: Separate measured sites from synthetic scale-up clients; fit preprocessing on training only.
- Evidence: [source](https://arxiv.org/pdf/2211.15220); P08 section 4.1; author dataset directory.

## D10 Abilene demand matrices

- Studies: P09.
- Contents: Origin-destination demand series.
- Tasks: Forecast uncertainty and traffic engineering.
- Access: [Resource link](https://www.cs.utexas.edu/~yzhang/research/AbileneTM/). Original-host index verified; exact P09 preprocessing not verified.
- License evidence: Not verified.
- Capability: Temporal targets support forecast-error evaluation.
- Limit: No incident root causes or operator remediation labels.
- Split/version check: P09 has conflicting time-granularity statements; check exact version before comparison.
- Evidence: [source](https://www.cs.utexas.edu/~yzhang/research/AbileneTM/); P09 sections III-A and V-A; host index.

## D11 GEANT demand matrices

- Studies: P09.
- Contents: Origin-destination traffic demands.
- Tasks: Forecasting and traffic engineering.
- Access: [Resource link](http://sndlib.zib.de/home.action). Repository route identified; HTTPS retrieval failed; exact P09 archive unresolved.
- License evidence: Not verified.
- Capability: A second network can test transfer if preprocessing is aligned.
- Limit: Not a 5G fault or action dataset.
- Split/version check: Resolve granularity and units against original files; preserve train/test chronology.
- Evidence: [source](https://arxiv.org/html/2602.11759v1); P09 V-A and reference 22.

## D12 CERNET demand matrices

- Studies: P09.
- Contents: Origin-destination demand series.
- Tasks: Forecasting and traffic engineering.
- Access: Usage verified in paper; exact download/version unresolved.
- License evidence: Not verified.
- Capability: Additional topology for comparative forecasting.
- Limit: Unresolved provenance prevents a reproducible download claim.
- Split/version check: Resolve original source and preprocessing before adopting as a benchmark.
- Evidence: [source](https://arxiv.org/html/2602.11759v1); P09 V-A.

## D13 5G-NIDD

- Studies: P12.
- Contents: Labeled benign and attack traffic/flows.
- Tasks: Intrusion detection.
- Access: [Resource link](https://github.com/yushan1986/5g-nidd). Author repository verified; public DOI endpoint failed in browser.
- License evidence: Dataset license not independently verified.
- Capability: Attack labels support detection, calibration and specified robustness experiments.
- Limit: No recovery-action outcomes; attack coverage is bounded.
- Split/version check: Audit identifiers, flows, capture sessions and temporal splits for leakage.
- Evidence: [source](https://github.com/yushan1986/5g-nidd); P12 dataset/evaluation; S03 descriptor and author README.

## How to use this in P1

Compare what evidence each resource can support, rather than ranking unlike datasets. Keep original measurements, synthetic augmentations, labels derived by a downstream paper, and experiment-generated action outcomes in separate columns. A new label derived from a KPI threshold is a study-specific target, not an independently validated incident report.

Recommended manuscript dimensions are provenance, management task, observation/action coverage, label construction, distribution-shift design, public access, licensing, and reproducibility. Report “not verified” as an extraction limitation; do not convert it to “does not exist.”

