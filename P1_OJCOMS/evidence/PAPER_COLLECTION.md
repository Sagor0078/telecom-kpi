# P1 paper collection

Search cutoff: 27 September 2026. This targeted initial collection contains 12 included primary study families, 4 background surveys, 3 dataset-provenance sources, 3 pending records, and 2 explicit scope exclusions. These are curated-record counts, not database hit counts or a PRISMA flow. Screening used abstracts and relevant full-text methods/evaluation sections, not independent dual review. Publication status refers to evidence actually checked.

## Included primary studies

### P01 TelecomTS: A Multi-Modal Observability Dataset for Time Series and Language Analysis

Austin Feng; Andreas Varvarigos; Ioannis Panitsas; Daniela Fernandez; Jinbiao Wei; Yuwei Guo; Jialin Chen; Ali Maatouk; Leandros Tassiulas; Rex Ying. 2025. Preprint version examined; peer-reviewed publication not verified.

[Publication record](https://arxiv.org/abs/2510.06063) · [Examined text](https://arxiv.org/html/2510.06063v1)

- Task and method: Fault detection and diagnosis; Time-series models and language models.
- Trust focus: Reliability; diagnostic explanation.
- Evaluation: Offline evaluation of lab telemetry plus synthetic faults.
- Inclusion: Dataset paper with direct telecom diagnosis benchmarks.
- Dataset links: D01 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections 3.1–3.4 and 4.1–4.3.
- Appraisal: Anomaly-class prediction is evaluated; this is not interventional causal identification.

### P02 EXPLORA: AI/ML EXPLainability for the Open RAN

Claudio Fiandrino; Leonardo Bonati; Salvatore D'Oro; Michele Polese; Tommaso Melodia; Joerg Widmer. 2023. Published, Proceedings of the ACM on Networking / CoNEXT 2023.

[Publication record](https://doi.org/10.1145/3629141) · [Examined text](https://par.nsf.gov/servlets/purl/10546212)

- Task and method: RAN slicing and scheduling; DRL with attributed-graph explanations.
- Trust focus: Explainability; action steering.
- Evaluation: Hardware-in-the-loop emulation.
- Inclusion: Explicit explanations connected to management actions.
- Dataset links: D03 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections 4–6; author artifact README.
- Appraisal: KPI improvement does not by itself validate operator comprehension.

### P03 ColO-RAN: Developing Machine Learning-based xApps for Open RAN Closed-loop Control on Programmable Experimental Platforms

Michele Polese; Leonardo Bonati; Salvatore D'Oro; Stefano Basagni; Tommaso Melodia. 2022. IEEE Transactions on Mobile Computing; 2022 online citation verified via project page.

[Publication record](https://arxiv.org/abs/2112.09559) · [Examined text](https://arxiv.org/pdf/2112.09559v2)

- Task and method: RAN slicing and scheduling; DRL xApps.
- Trust focus: Reproducibility; deployment realism.
- Evaluation: Colosseum emulation and Arena testbed.
- Inclusion: Management-control study and source of reusable measurements.
- Dataset links: D02 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Experimental evaluation; dataset README.
- Appraisal: Public static-scenario traces cover less than the complete platform capability.

### P04 RouteNet-Fermi: Network Modeling with Graph Neural Networks

Miquel Ferriol-Galmés; Jordi Paillisse; José Suárez-Varela; Krzysztof Rusek; Shihan Xiao; Xiang Shi; Xiangle Cheng; Pere Barlet-Ros; Albert Cabellos-Aparicio. 2023. Published, IEEE/ACM Transactions on Networking.

[Publication record](https://doi.org/10.1109/TNET.2023.3269983) · [Examined text](https://arxiv.org/pdf/2212.12070v3)

- Task and method: Network planning and performance modeling; Graph neural network.
- Trust focus: Generalization; simulation-to-reality transfer.
- Evaluation: Simulation with physical-testbed and real-trace evaluations.
- Inclusion: Management-enabling model with explicit generalization experiments.
- Dataset links: D04 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Evaluation sections; official experiment directories.
- Appraisal: Prediction accuracy is not evidence of safe action execution.

### P05 SafeSlice: Enabling SLA-Compliant O-RAN Slicing via Safe Deep Reinforcement Learning

Ahmad M. Nagib; Hatem Abou-Zeid; Hossam S. Hassanein. 2025. ICMLCN 2025 acceptance stated on author arXiv record.

[Publication record](https://arxiv.org/abs/2503.12753) · [Examined text](https://arxiv.org/html/2503.12753v1)

- Task and method: RAN resource allocation; Safe DRL and learned cost model.
- Trust focus: Safety; constraint robustness.
- Evaluation: Simulation driven partly by measured VR traffic.
- Inclusion: Explicit state-wise and trajectory-wise SLA constraints.
- Dataset links: D05 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections III-C and IV-A; Table I; reference 12.
- Appraisal: Learned safety estimates require validation under shift; no universal guarantee inferred.

### P06 OnSlicing: Online End-to-End Network Slicing with Reinforcement Learning

Qiang Liu; Nakjung Choi; Tao Han. 2021. Published, ACM CoNEXT 2021.

[Publication record](https://doi.org/10.1145/3485983.3494850) · [Examined text](https://arxiv.org/pdf/2111.01616v1)

- Task and method: Cross-domain slice orchestration; Constrained DRL; imitation; baseline switching.
- Trust focus: Safety; fallback control.
- Evaluation: Physical testbed and emulation.
- Inclusion: Cross-domain resource control with SLA-aware fallback.
- Dataset links: D06, D07 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections 6, 7.1 and 9.
- Appraisal: Trace-derived workloads are transformed; they are not original operator action logs.

### P07 DeepCog: Optimizing Resource Provisioning in Network Slicing With AI-Based Capacity Forecasting

Dario Bega; Marco Gramaglia; Marco Fiore; Albert Banchs; Xavier Costa-Perez. 2020. Published, IEEE Journal on Selected Areas in Communications.

[Publication record](https://doi.org/10.1109/JSAC.2019.2959245) · [Examined text](https://dspace.networks.imdea.org/bitstream/handle/20.500.12761/770/bega_jsac19.pdf?isAllowed=y&sequence=1)

- Task and method: Capacity provisioning; Deep neural forecasting with cost-aware loss.
- Trust focus: Service violations; operational cost.
- Evaluation: Offline analysis of operational measurements.
- Inclusion: Links forecasting to provisioning costs rather than accuracy alone.
- Dataset links: D08 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Section V, data description and evaluation split.
- Appraisal: Real measurements do not establish live deployment of the controller.

### P08 Federated Learning for 5G Base Station Traffic Forecasting

Vasileios Perifanis; Nikolaos Pavlidis; Remous-Aris Koutsiamanis; Pavlos S. Efraimidis. 2023. Published, Computer Networks.

[Publication record](https://doi.org/10.1016/j.comnet.2023.109950) · [Examined text](https://arxiv.org/pdf/2211.15220)

- Task and method: Base-station traffic forecasting; Federated neural learning.
- Trust focus: Data locality; non-IID learning; efficiency.
- Evaluation: Offline LTE measurements; synthetic scale-up.
- Inclusion: Distributed management analytics with released data and code.
- Dataset links: D09 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections 3.2.1 and 4.1; author repository.
- Appraisal: Despite the title, the measured data are LTE; federation alone proves no privacy bound.

### P09 Tubo: A Tailored ML Framework for Reliable Network Traffic Forecasting

Zhihang Yuan; Leyang Xue; Waleed Ahsan; Mahesh K. Marina. 2026. Preprint examined; author notes shorter ICDCS 2025 version.

[Publication record](https://arxiv.org/abs/2602.11759) · [Examined text](https://arxiv.org/html/2602.11759v1)

- Task and method: Traffic engineering; Forecast ensembles; MC dropout; calibration.
- Trust focus: Uncertainty; burst robustness.
- Evaluation: Offline demand matrices and downstream TE evaluation.
- Inclusion: Explicit uncertainty and management-outcome evaluation.
- Dataset links: D10, D11, D12 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections III-A, IV-D and V-A.
- Appraisal: Granularity statements conflict; calibration text alternates between training, validation and test outcomes. Resolve before reproducing.

### P10 Physically Constrained Federated Additive Models for O-RAN SLA-Risk Prediction

Aubida A. Al-Hameed; Mohammed M. H. Qazzaz; Maryam Hafeez; Syed A. Zaidi. 2026. Preprint; peer review not verified.

[Publication record](https://arxiv.org/abs/2607.21665) · [Examined text](https://arxiv.org/html/2607.21665v1)

- Task and method: Slice service assurance; Federated monotone neural additive model.
- Trust focus: Interpretability; physical consistency.
- Evaluation: Offline ColO-RAN traces.
- Inclusion: Interpretable risk prediction linked to a verified dataset.
- Dataset links: D02 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Sections II-F and III-A–III-C.
- Appraisal: Deployment architecture is distinct from evidence of live closed-loop deployment.

### P11 Z2-ACT: End-to-End Verifiable Agentic Intent Control for Open 6G RAN

Sunder Ali Khowaja; Kapal Dev; George C. Alexandropoulos. 2026. Preprint; peer review not verified.

[Publication record](https://arxiv.org/abs/2608.21049) · [Examined text](https://arxiv.org/html/2608.21049v1)

- Task and method: Intent-based RAN control; LLM intent translation and verification gates.
- Trust focus: Auditability; safety; adversarial intents.
- Evaluation: Trace replay plus separate non-real-time LLM path.
- Inclusion: Emerging agentic assurance study using existing public measurements.
- Dataset links: D02 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Section V, especially V-D.
- Appraisal: Clarify apparently conflicting implementation statements about LLM use; replay does not establish causal closed-loop effects.

### P12 5G-NIDD: A Comprehensive Network Intrusion Detection Dataset Generated over 5G Wireless Network

Sehan Samarakoon; Yushan Siriwardhana; Pawani Porambage; Madhusanka Liyanage; Sang-Yoon Chang; Jinoh Kim; Jonghyun Kim; Mika Ylianttila. 2022. Author manuscript examined; related 2025 descriptor tracked separately as S03.

[Publication record](https://arxiv.org/abs/2212.01298) · [Examined text](https://arxiv.org/pdf/2212.01298)

- Task and method: Network security monitoring; Supervised ML baselines.
- Trust focus: Security detection; reproducibility.
- Evaluation: Functional 5G test-network measurements.
- Inclusion: Telecom-specific dataset with ML intrusion-detection evaluation.
- Dataset links: D13 in [the catalogue](DATASET_CATALOGUE.md).
- Evidence locator: Dataset creation and evaluation sections; author release repository.
- Appraisal: Attack labels do not supply corrective actions or service-recovery outcomes.

## Background, provenance and screening decisions

- **R01 — background_survey:** [Explainable AI in 6G O-RAN: A Tutorial and Survey on Architecture, Use Cases, Challenges, and Future Research](https://arxiv.org/abs/2307.00319). Prior-survey comparator for O-RAN architecture and explanation; not primary dataset evidence.

- **R02 — background_survey:** [A Survey on Explainable Artificial Intelligence for Internet Traffic Classification and Prediction, and Intrusion Detection](https://doi.org/10.1109/COMST.2024.3504955). Prior-survey comparator for traffic analysis and XAI; publisher abstract inspected.

- **R03 — background_survey:** [A Comprehensive Survey on LLM-Based Network Management and Operations](https://doi.org/10.1002/nem.70029). Prior-survey comparator for LLM management; publisher text inspected.

- **R04 — background_survey:** [Towards fully autonomous network management: A survey on LLM-based Multi-Agent Systems](https://doi.org/10.1016/j.icte.2026.07.003). Recent overlap comparator for agentic management; publisher abstract and methodology inspected.

- **S01 — dataset_provenance:** [Virtual Reality Gaming on the Cloud: A Reality Check](https://arxiv.org/abs/2109.10114). P05 reference 12; inspected original PDF and reference 16 to locate VR data.

- **S02 — dataset_provenance:** [A multi-source dataset of urban life in the city of Milan and the Province of Trentino](https://doi.org/10.1038/sdata.2015.55). Supports D07 provenance; checked institutional publication record and provider catalogue.

- **S03 — dataset_provenance:** [Descriptor: 5G Wireless Network Intrusion Detection Dataset (5G-NIDD)](https://doi.org/10.1109/IEEEDATA.2025.3592888). 2025 descriptor verified in author release README; same dataset family as P12, not an independent benchmark.

- **Q01 — pending_primary_verification:** [Diagnosis Based on Genetic Fuzzy Algorithms for LTE Self-Healing](https://doi.org/10.1109/TVT.2015.2414296). Relevant classical computational-intelligence candidate; publisher retrieval failed; do not derive dataset claims yet.

- **Q02 — pending_fulltext:** [An empirical assessment of ML models for 5G network intrusion detection: A data leakage-free approach](https://www.sciencedirect.com/science/article/pii/S2772671124001700). Relevant leakage-analysis candidate; full-text retrieval failed; retain for follow-up.

- **Q03 — pending_date_verification:** [A survey of the integration between machine learning and artificial intelligence techniques in software-defined networking](https://doi.org/10.1016/j.neunet.2026.109339). Publisher listing gives January 2027 issue; online-first date before cutoff not established. Excluded from current synthesis.

- **X01 — exclude_scope:** [Can a large language model be a gaslighter?](https://arxiv.org/abs/2410.09181). DeepCoG name collision; no telecom-management contribution.

- **X02 — exclude_scope:** [Spatial–temporal uncertainty-aware graph networks for promoting accuracy and reliability of traffic forecasting](https://www.sciencedirect.com/science/article/pii/S0957417423026453). Road traffic and PEMSD7-M; outside telecom scope.

## Coverage limits

This set covers diagnosis, RAN control, cross-domain slicing, security monitoring, forecasting, uncertainty, federated learning, and agentic assurance. It is weighted toward neural methods and accessible recent papers. Fuzzy, evolutionary, swarm, energy-management, transport/core fault-management, fairness, and operator-study evidence require further systematic searching. Do not claim comprehensive method coverage or field-wide prevalence from these records.

