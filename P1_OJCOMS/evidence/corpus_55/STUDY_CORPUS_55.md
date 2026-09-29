# P1: 55-study working review corpus

**Title:** Trustworthy Computational Intelligence for Autonomous Telecom Network Management: A Comprehensive Review  
**Target:** IEEE Open Journal of the Communications Society (OJ-COMS)  
**Updated:** 28 September 2026

55 selected primary-study records: **12 inherited records + 43 additions**. Surveys and dataset-only background references are not added to inflate the count. Benchmark papers with original empirical evaluations can be included. These are study records, not 55 independent datasets or fully appraised studies.

**Readiness:** 12 inherited targeted full-text extractions; 41 additions screened using primary abstracts/available text; 2 additions (P53–P54) have verified bibliographic/topical relevance but require abstract and evaluation extraction. All require a consistent final quality appraisal. The original 12-study evidence file is preserved. This is a targeted working corpus, not an exhaustive search or a completed systematic review. No PRISMA retrieval or exclusion counts have been invented.

**Scope:** Telecom access, slicing, transport/SDN and management-enabling forecasting, plus explicitly identified transferable data-center configuration/diagnosis evidence. CI includes neural models, traditional ML, fuzzy rules, evolutionary optimization and hybrid methods. Trust relevance is a reviewer rationale, not an assertion that every study proves trustworthiness. Selection prioritizes topical breadth; it is not a quality or citation-impact ranking.

**Dates:** ArXiv records use first submission year; other additions use publisher-deposited publication year. Existing records retain their documented year. These dates are unsuitable for claims about field-wide publication trends without normalization. Publication DOI, when available, identifies the paired published report. A preprint alone is not marked peer reviewed.

## Coverage

| Theme | Studies |
|---|---:|
| Fault diagnosis and assurance | 10 |
| RAN control and slicing | 13 |
| Routing and network modeling | 11 |
| Traffic forecasting | 8 |
| Configuration and operator assistance | 5 |
| Security and privacy | 3 |
| Energy and evolutionary optimization | 5 |

## Suggested reading sequence

Start with EXPLORA (P02), ColO-RAN (P03), RouteNet-Fermi (P04), SafeSlice (P05), OnSlicing (P06), Atlas (P26), NetConfEval (P36), NetAssistant (P38), and genetic-fuzzy diagnosis (P53). Then compare within each task, adding the recent manuscripts as an emerging-evidence layer. This sequence is editorial guidance, not a quality score.

## Study catalogue

### Fault diagnosis and assurance

**P01 · 2025 · [TelecomTS: A Multi-Modal Observability Dataset for Time Series and Language Analysis](https://arxiv.org/abs/2510.06063)**  
Authors: Austin Feng; Andreas Varvarigos; Ioannis Panitsas; Daniela Fernandez; Jinbiao Wei; Yuwei Guo; Jialin Chen; Ali Maatouk; Leandros Tassiulas; Rex Ying.  
Methods: Deep learning, Language models (architecture unverified).  
Evaluation: Offline evaluation of lab telemetry plus synthetic faults.  
Review relevance: Reliability; diagnostic explanation.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Preprint version examined; peer-reviewed publication not verified.

**P30 · 2015 · [Data mining for fuzzy diagnosis systems in LTE networks](https://www.sciencedirect.com/science/article/pii/S0957417415003590)**  
Authors: Emil J. Khatib; Raquel Barco; Ana Gómez-Andrades; Pablo Muñoz; Inmaculada Serrano.  
Methods: Fuzzy systems, Traditional ML.  
Evaluation: Diagnosis from solved LTE cases; live-network and sensitivity evaluation.  
Review relevance: Interpretability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P34 · 2018 · [Self‐Organized Cell Outage Detection Architecture and Approach for 5G H‐CRAN](https://onlinelibrary.wiley.com/doi/10.1155/2018/6201386)**  
Authors: Peng Yu; Fanqin Zhou; Tao Zhang; Wenjing Li; Lei Feng; Xuesong Qiu.  
Methods: Traditional ML.  
Evaluation: Simulated outage detection using modified local-outlier analysis.  
Review relevance: Reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P35 · 2019 · [Assessment of Deep Learning Methodology for Self-Organizing 5G Networks](https://www.mdpi.com/2076-3417/9/15/2975)**  
Authors: Muhammad Zeeshan Asghar; Mudassar Abbas; Khaula Zeeshan; Pyry Kotilainen; Timo Hämäläinen.  
Methods: Deep learning.  
Evaluation: Empirical self-organizing-network use cases including simulated outage detection.  
Review relevance: Reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P40 · 2020 · [Neuromorphic AI Empowered Root Cause Analysis of Faults in Emerging Networks](https://arxiv.org/abs/2005.01472)**  
Authors: Bothe, Shruti; Masood, Usama; Farooq, Hasan; Imran, Ali.  
Methods: Traditional ML, Deep learning, Neuromorphic.  
Evaluation: Generated fault-specific radio maps; comparison of diagnosis models.  
Review relevance: Reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P41 · 2019 · [A Machine Learning framework for Sleeping Cell Detection in a Smart-city IoT Telecommunications Infrastructure](https://arxiv.org/abs/1910.01092)**  
Authors: Manzanilla-Salazar, Orestes; Malandra, Filippo; Mellah, Hakim; Wette, Constant; Sanso, Brunilde.  
Methods: Traditional ML.  
Evaluation: Simulated KPIs on city-based layouts; detection discrimination and false alarms.  
Review relevance: Reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P42 · 2016 · [Combination of multiple diagnosis systems in Self-Healing networks](https://www.sciencedirect.com/science/article/pii/S0957417416303773)**  
Authors: David Palacios; Emil J. Khatib; Raquel Barco.  
Methods: Traditional ML.  
Evaluation: Combined diagnosis systems evaluated using simulated and live LTE cases.  
Review relevance: Reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P53 · 2016 · [Diagnosis Based on Genetic Fuzzy Algorithms for LTE Self-Healing](https://doi.org/10.1109/TVT.2015.2414296)**  
Authors: Emil J. Khatib; Raquel Barco; Ana Gomez-Andrades; Inmaculada Serrano.  
Methods: Fuzzy systems, Evolutionary / swarm.  
Evaluation: Fuzzy diagnosis with genetic rule learning; detailed evaluation extraction pending.  
Review relevance: Interpretability.  
Evidence depth: Bibliographic and topical screening; abstract extraction pending.  
Status: Publisher bibliographic record verified.

**P54 · 2017 · [Root Cause Analysis Based on Temporal Analysis of Metrics Toward Self-Organizing 5G Networks](https://doi.org/10.1109/TVT.2016.2586143)**  
Authors: Pablo Munoz; Isabel de la Bandera; Emil J. Khatib; Ana Gomez-Andrades; Inmaculada Serrano; Raquel Barco.  
Methods: Statistical diagnosis.  
Evaluation: Temporal metric analysis for fault diagnosis; detailed evaluation extraction pending.  
Review relevance: Diagnostic reliability.  
Evidence depth: Bibliographic and topical screening; abstract extraction pending.  
Status: Publisher bibliographic record verified.

**P55 · 2017 · [A method for identifying faulty cells using a classification tree-based UE diagnosis in LTE](https://link.springer.com/article/10.1186/s13638-017-0914-3)**  
Authors: P. Muñoz; R. Barco; E. Cruz; A. Gómez-Andrades; E. J. Khatib; N. Faour.  
Methods: Traditional ML.  
Evaluation: UE-level classification-tree diagnosis aggregated to faulty-cell identification.  
Review relevance: Interpretability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.


### RAN control and slicing

**P02 · 2023 · [EXPLORA: AI/ML EXPLainability for the Open RAN](https://doi.org/10.1145/3629141)**  
Authors: Claudio Fiandrino; Leonardo Bonati; Salvatore D'Oro; Michele Polese; Tommaso Melodia; Joerg Widmer.  
Methods: DRL, Graph explanations.  
Evaluation: Hardware-in-the-loop emulation.  
Review relevance: Explainability; action steering.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Published, Proceedings of the ACM on Networking / CoNEXT 2023.

**P03 · 2022 · [ColO-RAN: Developing Machine Learning-based xApps for Open RAN Closed-loop Control on Programmable Experimental Platforms](https://arxiv.org/abs/2112.09559)**  
Authors: Michele Polese; Leonardo Bonati; Salvatore D'Oro; Stefano Basagni; Tommaso Melodia.  
Methods: DRL.  
Evaluation: Colosseum emulation and Arena testbed.  
Review relevance: Reproducibility; deployment realism.  
Evidence depth: Inherited targeted full-text extraction.  
Status: IEEE Transactions on Mobile Computing; 2022 online citation verified via project page.

**P05 · 2025 · [SafeSlice: Enabling SLA-Compliant O-RAN Slicing via Safe Deep Reinforcement Learning](https://arxiv.org/abs/2503.12753)**  
Authors: Ahmad M. Nagib; Hatem Abou-Zeid; Hossam S. Hassanein.  
Methods: DRL.  
Evaluation: Simulation driven partly by measured VR traffic.  
Review relevance: Safety; constraint robustness.  
Evidence depth: Inherited targeted full-text extraction.  
Status: ICMLCN 2025 acceptance stated on author arXiv record.

**P06 · 2021 · [OnSlicing: Online End-to-End Network Slicing with Reinforcement Learning](https://doi.org/10.1145/3485983.3494850)**  
Authors: Qiang Liu; Nakjung Choi; Tao Han.  
Methods: DRL.  
Evaluation: Physical testbed and emulation.  
Review relevance: Safety; fallback control.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Published, ACM CoNEXT 2021.

**P10 · 2026 · [Physically Constrained Federated Additive Models for O-RAN SLA-Risk Prediction](https://arxiv.org/abs/2607.21665)**  
Authors: Aubida A. Al-Hameed; Mohammed M. H. Qazzaz; Maryam Hafeez; Syed A. Zaidi.  
Methods: Federated learning, Additive models.  
Evaluation: Offline ColO-RAN traces.  
Review relevance: Interpretability; physical consistency.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Preprint; peer review not verified.

**P23 · 2022 · [OrchestRAN: Network Automation through Orchestrated Intelligence in the Open RAN](https://arxiv.org/abs/2201.05632)**  
Authors: D'Oro, Salvatore; Bonati, Leonardo; Polese, Michele; Melodia, Tommaso.  
Methods: AI orchestration.  
Evaluation: Colosseum experiments; placement and timing of intelligence services.  
Review relevance: Deployment realism.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P24 · 2020 · [EdgeSlice: Slicing Wireless Edge Computing Network with Decentralized Deep Reinforcement Learning](https://arxiv.org/abs/2003.12911)**  
Authors: Liu, Qiang; Han, Tao; Moges, Ephraim.  
Methods: DRL.  
Evaluation: Wireless-edge prototype and trace-driven simulations; service requirements.  
Review relevance: SLA constraints.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P25 · 2020 · [DeepSlicing: Deep Reinforcement Learning Assisted Resource Allocation for Network Slicing](https://arxiv.org/abs/2008.07614)**  
Authors: Liu, Qiang; Han, Tao; Zhang, Ning; Wang, Ye.  
Methods: DRL, Mathematical optimization.  
Evaluation: Network slicing simulations with distributed resource allocation.  
Review relevance: SLA constraints.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P26 · 2022 · [Atlas: Automate Online Service Configuration in Network Slicing](https://arxiv.org/abs/2210.16902)**  
Authors: Liu, Qiang; Choi, Nakjung; Han, Tao.  
Methods: Bayesian optimization, Deep learning.  
Evaluation: Prototype slicing configuration; QoE and resource use during online adaptation.  
Review relevance: Safe exploration.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P31 · 2021 · [Dynamic traffic forecasting and fuzzy-based optimized admission control in federated 5G-open RAN networks](https://link.springer.com/article/10.1007/s00521-021-06206-0)**  
Authors: Abida Perveen; Raouf Abozariba; Mohammad Patwary; Adel Aneiba.  
Methods: Fuzzy systems, Evolutionary / swarm.  
Evaluation: Forecasting and admission-control evaluation for federated networks.  
Review relevance: QoS constraints.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P44 · 2020 · [A Machine Learning Approach to 5G Infrastructure Market Optimization](https://www.it.uc3m.es/banchs/papers/tmc19.pdf)**  
Authors: Dario Bega; Marco Gramaglia; Albert Banchs; Vincenzo Sciancalepore; Xavier Costa-Perez.  
Methods: DRL.  
Evaluation: Neural admission control for slice requests; revenue and SLA-constrained allocation.  
Review relevance: SLA constraints.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P45 · 2022 · [Programmable and Customized Intelligence for Traffic Steering in 5G Networks Using Open RAN Architectures](https://arxiv.org/abs/2209.14171)**  
Authors: Lacava, Andrea; Polese, Michele; Sivaraj, Rajarajan; Soundrarajan, Rahul; Bhati, Bhawani Shanker; Singh, Tarunjeet; Zugno, Tommaso; Cuomo, Francesca; Melodia, Tommaso.  
Methods: DRL, Deep learning.  
Evaluation: Near-real-time RIC with ns-3 radio simulation; steering and mobility outcomes.  
Review relevance: Deployment realism.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P46 · 2026 · [Demystifying Deep Reinforcement Learning: A Neuro-Symbolic Framework for Interpretable Open RAN Automation](https://arxiv.org/abs/2605.10648)**  
Authors: Lu, Jie; Yan, Peihao; Tan, Pang-Ning; Hou, Y. Thomas; Zeng, Huacheng.  
Methods: DRL, Neuro-symbolic.  
Evaluation: Two O-RAN testbed tasks; interpretable policy extraction and retained performance.  
Review relevance: Interpretability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.


### Routing and network modeling

**P04 · 2023 · [RouteNet-Fermi: Network Modeling with Graph Neural Networks](https://doi.org/10.1109/TNET.2023.3269983)**  
Authors: Miquel Ferriol-Galmés; Jordi Paillisse; José Suárez-Varela; Krzysztof Rusek; Shihan Xiao; Xiang Shi; Xiangle Cheng; Pere Barlet-Ros; Albert Cabellos-Aparicio.  
Methods: GNN.  
Evaluation: Simulation with physical-testbed and real-trace evaluations.  
Review relevance: Generalization; simulation-to-reality transfer.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Published, IEEE/ACM Transactions on Networking.

**P13 · 2019 · [RouteNet: Leveraging Graph Neural Networks for network modeling and optimization in SDN](https://arxiv.org/abs/1910.01508)**  
Authors: Rusek, Krzysztof; Suárez-Varela, José; Almasan, Paul; Barlet-Ros, Pere; Cabellos-Aparicio, Albert.  
Methods: GNN.  
Evaluation: Network performance prediction across topologies and routing configurations.  
Review relevance: Generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P14 · 2022 · [RouteNet-Erlang: A Graph Neural Network for Network Performance Evaluation](https://arxiv.org/abs/2202.13956)**  
Authors: Ferriol-Galmés, Miquel; Rusek, Krzysztof; Suárez-Varela, José; Xiao, Shihan; Cheng, Xiangle; Barlet-Ros, Pere; Cabellos-Aparicio, Albert.  
Methods: GNN.  
Evaluation: Network modeling under complex traffic and queue policies; queuing-theory comparator.  
Review relevance: Generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P15 · 2025 · [RouteNet-Gauss: Hardware-Enhanced Network Modeling with Machine Learning](https://arxiv.org/abs/2501.08848)**  
Authors: Güemes-Palau, Carlos; Ferriol-Galmés, Miquel; Paillisse-Vilanova, Jordi; López-Brescó, Albert; Barlet-Ros, Pere; Cabellos-Aparicio, Albert.  
Methods: GNN.  
Evaluation: Hardware-generated network measurements for performance prediction.  
Review relevance: Deployment realism.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P16 · 2019 · [Deep Reinforcement Learning meets Graph Neural Networks: exploring a routing optimization use case](https://arxiv.org/abs/1910.07421)**  
Authors: Almasan, Paul; Suárez-Varela, José; Rusek, Krzysztof; Barlet-Ros, Pere; Cabellos-Aparicio, Albert.  
Methods: GNN, DRL.  
Evaluation: Routing experiments across unseen network topologies.  
Review relevance: Generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P17 · 2022 · [A generic intelligent routing method using deep reinforcement learning with graph neural networks](https://doi.org/10.1049/cmu2.12487)**  
Authors: Wanwei Huang; Bo Yuan; Sunan Wang; Jianwei Zhang; Junfei Li; Xiaohui Zhang.  
Methods: GNN, DRL.  
Evaluation: SDN routing experiments; generalization and routing performance.  
Review relevance: Generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P18 · 2022 · [An Approach to Combine the Power of Deep Reinforcement Learning with a Graph Neural Network for Routing Optimization](https://www.mdpi.com/2079-9292/11/3/368)**  
Authors: Bo Chen; Di Zhu; Yuwei Wang; Peng Zhang.  
Methods: GNN, DRL.  
Evaluation: AutoGNN routing optimization; delay and topology variation.  
Review relevance: Generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P19 · 2025 · [Towards Robust Routing: Enabling Long-Range Perception with the Power of Graph Transformers and Deep Reinforcement Learning in Software-Defined Networks](https://www.mdpi.com/2079-9292/14/3/476)**  
Authors: Xinyuan Li; Junze Li; Jingli Zhou; Jun Liu.  
Methods: GNN, Transformer / LLM, DRL.  
Evaluation: Graph-transformer routing experiments in SDN.  
Review relevance: Robustness.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P20 · 2019 · [DeepRMSA: A Deep Reinforcement Learning Framework for Routing, Modulation and Spectrum Assignment in Elastic Optical Networks](https://arxiv.org/abs/1905.02248)**  
Authors: Chen, Xiaoliang; Li, Baojia; Proietti, Roberto; Lu, Hongbo; Zhu, Zuqing; Yoo, S. J. Ben.  
Methods: DRL.  
Evaluation: Simulated optical networks; blocking probability and training behavior.  
Review relevance: Training stability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P21 · 2020 · [CFR-RL: Traffic Engineering with Reinforcement Learning in SDN](https://arxiv.org/abs/2004.11986)**  
Authors: Zhang, Junjie; Ye, Minghao; Guo, Zehua; Yen, Chen-Yu; Chao, H. Jonathan.  
Methods: DRL, Mathematical optimization.  
Evaluation: Critical-flow selection and rerouting; link utilization and control burden.  
Review relevance: Operational efficiency.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P22 · 2024 · [OpticGAI: Generative AI-aided Deep Reinforcement Learning for Optical Networks Optimization](https://arxiv.org/abs/2406.15906)**  
Authors: Li, Siyuan; Lin, Xi; Liu, Yaju; Li, Gaolei; Li, Jianhua.  
Methods: DRL, Generative policy model.  
Evaluation: Simulated wavelength and spectrum assignment; reward and blocking rate.  
Review relevance: Operational efficiency.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.


### Traffic forecasting

**P07 · 2020 · [DeepCog: Optimizing Resource Provisioning in Network Slicing With AI-Based Capacity Forecasting](https://doi.org/10.1109/JSAC.2019.2959245)**  
Authors: Dario Bega; Marco Gramaglia; Marco Fiore; Albert Banchs; Xavier Costa-Perez.  
Methods: Deep learning.  
Evaluation: Offline analysis of operational measurements.  
Review relevance: Service violations; operational cost.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Published, IEEE Journal on Selected Areas in Communications.

**P08 · 2023 · [Federated Learning for 5G Base Station Traffic Forecasting](https://doi.org/10.1016/j.comnet.2023.109950)**  
Authors: Vasileios Perifanis; Nikolaos Pavlidis; Remous-Aris Koutsiamanis; Pavlos S. Efraimidis.  
Methods: Federated learning, Deep learning.  
Evaluation: Offline LTE measurements; synthetic scale-up.  
Review relevance: Data locality; non-IID learning; efficiency.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Published, Computer Networks.

**P09 · 2026 · [Tubo: A Tailored ML Framework for Reliable Network Traffic Forecasting](https://arxiv.org/abs/2602.11759)**  
Authors: Zhihang Yuan; Leyang Xue; Waleed Ahsan; Mahesh K. Marina.  
Methods: Deep learning.  
Evaluation: Offline demand matrices and downstream TE evaluation.  
Review relevance: Uncertainty; burst robustness.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Preprint examined; author notes shorter ICDCS 2025 version.

**P27 · 2024 · [Transformer-Based Wireless Traffic Prediction and Network Optimization in O-RAN](https://arxiv.org/abs/2403.10808)**  
Authors: Habib, Md Arafat; Iturria-Rivera, Pedro Enrique; Ozcan, Yigit; Elsayed, Medhat; Bavand, Majid; Gaigalas, Raimundus; Erol-Kantarci, Melike.  
Methods: Transformer / LLM, DRL.  
Evaluation: Urban-network simulation connecting traffic prediction to steering and sleep decisions.  
Review relevance: Energy and service tradeoff.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.

**P47 · 2025 · [A hybrid spatiotemporal LSTM and transformer network for cellular traffic prediction](https://www.sciencedirect.com/science/article/pii/S138912862500636X)**  
Authors: A-Min Li; Jingqi Li.  
Methods: Deep learning, Transformer / LLM.  
Evaluation: Cellular-traffic forecasting using spatiotemporal recurrence and attention.  
Review relevance: Prediction reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P48 · 2023 · [Traffic-Tran: A Parallel Multi-encoder Structure for Cellular Traffic Prediction](https://eudl.eu/doi/10.1007/978-3-031-34790-0_26)**  
Authors: Shilong Fan; Boyuan Zhang; Xinyu Gu.  
Methods: Transformer / LLM.  
Evaluation: Real-traffic forecasting; predictive accuracy and model efficiency.  
Review relevance: Prediction reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P49 · 2025 · [DP-LET: An Efficient Spatio-Temporal Network Traffic Prediction Framework](https://arxiv.org/abs/2504.03792)**  
Authors: Wang, Xintong; Nan, Haihan; Li, Ruidong; Wu, Huaming.  
Methods: Deep learning, Transformer / LLM.  
Evaluation: Cellular-traffic prediction with convolution and attention.  
Review relevance: Prediction reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; linked publication DOI provided on arXiv.

**P52 · 2026 · [Parameter Efficient Hybrid Transformer (PEHT) for Network Traffic Prediction via Dynamic Urban Congestion Integration](https://arxiv.org/abs/2606.28274)**  
Authors: Rezaei, Abdolazim; Sookhak, Mehdi; Haghparast, Mahboobeh.  
Methods: Transformer / LLM.  
Evaluation: Milan telecom data plus synthetic congestion inputs.  
Review relevance: Prediction reliability.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.


### Configuration and operator assistance

**P11 · 2026 · [Z2-ACT: End-to-End Verifiable Agentic Intent Control for Open 6G RAN](https://arxiv.org/abs/2608.21049)**  
Authors: Sunder Ali Khowaja; Kapal Dev; George C. Alexandropoulos.  
Methods: Transformer / LLM.  
Evaluation: Trace replay plus separate non-real-time LLM path.  
Review relevance: Auditability; safety; adversarial intents.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Preprint; peer review not verified.

**P36 · 2024 · [NetConfEval: Can LLMs Facilitate Network Configuration?](https://aliireza.github.io/files/netconfeval-conext24.pdf)**  
Authors: Changjie Wang; Mariano Scazzariello; Alireza Farshin; Simone Ferlin; Dejan Kostić; Marco Chiesa.  
Methods: Transformer / LLM.  
Evaluation: Benchmarks for specifications, APIs, routing code and device configurations.  
Review relevance: Configuration correctness.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P37 · 2024 · [Configtrans: Network Configuration Translation Based on Large Language Models and Constraint Solving](https://ieeexplore.ieee.org/document/10858572/)**  
Authors: Naigong Zheng; Fuliang Li; Ziming Li; Yu Yang; Yimo Hao; Chenyang Liu; Xingwei Wang.  
Methods: Transformer / LLM, Mathematical optimization.  
Evaluation: Cross-device configuration translation with constraint solving.  
Review relevance: Configuration correctness.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P38 · 2024 · [NetAssistant: Dialogue Based Network Diagnosis in Data Center Networks](https://www.usenix.org/conference/nsdi24/presentation/wang-haopei)**  
Authors: Haopei Wang; Anubhavnidhi Abhashkumar; Changyu Lin; Tianrong Zhang; Xiaoming Gu; Ning Ma; Chang Wu; Songlin Liu; Wei Zhou; Yongbin Dong; Weirong Jiang; Yi Wang.  
Methods: Dialogue system.  
Evaluation: Deployed data-center diagnostic assistant; operational support outcomes.  
Review relevance: Human oversight.  
Evidence depth: Primary abstract / available text screened.  
Status: Published, USENIX NSDI 2024.

**P39 · 2025 · [INTA: Intent-Based Translation for Network Configuration with LLM Agents](https://arxiv.org/abs/2501.08760)**  
Authors: Wei, Yunze; Xie, Xiaohui; Hu, Tianshuo; Zuo, Yiwei; Chen, Xinyi; Chi, Kaiwen; Cui, Yong.  
Methods: Transformer / LLM.  
Evaluation: Intent-to-configuration benchmarks with retrieval and syntax/semantic refinement.  
Review relevance: Configuration correctness.  
Evidence depth: Primary abstract / available text screened.  
Status: Author manuscript; publication status not independently confirmed.


### Security and privacy

**P12 · 2022 · [5G-NIDD: A Comprehensive Network Intrusion Detection Dataset Generated over 5G Wireless Network](https://arxiv.org/abs/2212.01298)**  
Authors: Sehan Samarakoon; Yushan Siriwardhana; Pawani Porambage; Madhusanka Liyanage; Sang-Yoon Chang; Jinoh Kim; Jonghyun Kim; Mika Ylianttila.  
Methods: Traditional ML.  
Evaluation: Functional 5G test-network measurements.  
Review relevance: Security detection; reproducibility.  
Evidence depth: Inherited targeted full-text extraction.  
Status: Author manuscript examined; related 2025 descriptor tracked separately as S03.

**P50 · 2024 · [Federated learning for 5G and beyond, a blessing and a curse- an experimental study on intrusion detection systems](https://orbilu.uni.lu/bitstream/10993/60424/1/_REV2__FL_Paper__black___final_.pdf)**  
Authors: Taki Eddine Toufik Djaidja; Bouziane Brik; Abdelwahab Boualouache; Sidi Mohammed Senouci; Yacine Ghamri-Doudane.  
Methods: Federated learning, Deep learning.  
Evaluation: Intrusion-detection experiments under IID and non-IID client data.  
Review relevance: Privacy and heterogeneity.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P51 · 2023 · [Digital Twin for Optimization of Slicing-Enabled Communication Networks: A Federated Graph Learning Approach](https://researchprofiles.canberra.edu.au/en/publications/digital-twin-for-optimization-of-slicing-enabled-communication-ne/)**  
Authors: Mohamed Abdel-Basset; Hossam Hawash; Karam M. Sallam; Ibrahim Elgendi; Kumudu Munasinghe.  
Methods: Federated learning, GNN, Transformer / LLM.  
Evaluation: Proof-of-concept network simulations for a federated graph digital twin.  
Review relevance: Privacy and generalization.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.


### Energy and evolutionary optimization

**P28 · 2017 · [An Efficient Energy Saving Scheme for Base Stations in 5G Networks with Separated Data and Control Planes Using Particle Swarm Optimization](https://www.mdpi.com/1996-1073/10/9/1417)**  
Authors: Min Kang; Yun Chung.  
Methods: Evolutionary / swarm.  
Evaluation: Numerical base-station activation and user-association optimization.  
Review relevance: Energy and service tradeoff.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P29 · 2015 · [Optimized base station sleeping and renewable energy procurement using PSO](https://ieeexplore.ieee.org/document/7256908/)**  
Authors: Qiang Wang; Hai-lin Liu.  
Methods: Evolutionary / swarm, Mathematical optimization.  
Evaluation: Numerical sleep scheduling and renewable procurement.  
Review relevance: Energy and service tradeoff.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P32 · 2025 · [Multi-objective optimization model and algorithm for network slicing with demand exceeding resources](https://www.sciencedirect.com/science/article/pii/S138912862500427X)**  
Authors: Wei Guo; Xiaoli Wang; Yuping Wang.  
Methods: Evolutionary / swarm.  
Evaluation: Simulated overload; service failures and slice delay.  
Review relevance: Resource scarcity.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P33 · 2026 · [Bi-Objective Optimization for Scalable Resource Scheduling in Dense IoT Deployments via 5G Network Slicing Using NSGA-II](https://www.mdpi.com/2673-4001/7/2/24)**  
Authors: Francesco Nucci; Gabriele Papadia.  
Methods: Evolutionary / swarm.  
Evaluation: Simulation and author-reported operational-traffic trace validation; Pareto quality and runtime.  
Review relevance: Constraint handling.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

**P43 · 2018 · [DeepNap: Data-Driven Base Station Sleeping Operations Through Deep Reinforcement Learning](https://network.ee.tsinghua.edu.cn/niulab/wp-content/uploads/2018/10/deepnap_CCN.pdf)**  
Authors: Jingchu Liu; Bhaskar Krishnamachari; Sheng Zhou; Zhisheng Niu.  
Methods: DRL.  
Evaluation: Traffic-driven base-station sleep-control evaluation.  
Review relevance: Energy and service tradeoff.  
Evidence depth: Primary abstract / available text screened.  
Status: Publisher bibliographic record verified.

## What remains before manuscript synthesis

1. Retrieve and assess complete texts, including P53–P54, and record page/section locators for every substantive claim.
2. Extract dataset versions, splits, baselines, seeds, uncertainty, failures, code/data access and operational outcomes in `evaluation_extraction_template.csv`. Blank values mean **not yet extracted**, not absent from the paper.
3. Deduplicate shared experiments and study versions. Keep DeepCog conference/journal, OrchestRAN extensions, and Tubo conference/preprint reports in one family. RouteNet generations represent distinct modeling contributions but may share artifacts; do not pool them as independent replications.
4. Extend reproducible database searches and backward/forward citation chasing, retain all screening decisions, and apply an explicit cutoff. Do not infer comprehensive coverage from reaching 55.
5. Compare results within comparable tasks and protocols. Forecast error, routing reward, IDS accuracy and configuration correctness cannot form one performance leaderboard.

## Files

- `corpus_55.csv`: editable study matrix.
- `corpus_55.json`: structured source of truth.
- `corpus_55.bib`: 55 citation records (minimal metadata; check venue formatting before submission).
- `metadata_verification.json`: publisher-deposited/arXiv metadata for additions.
- `search_queries.json`: retained targeted-search query trail, not an exhaustive search export.
- `evaluation_extraction_template.csv`: study-level full-text assessment worksheet.
- `../../notebooks/P1_Review_55_Studies.ipynb`: executed, self-contained review EDA and figure notebook.

A paper's scholarly value depends on the synthesis, evidence audit and research agenda. This corpus does not guarantee acceptance or citation impact.
