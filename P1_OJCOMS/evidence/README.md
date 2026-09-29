> **Latest corpus (28 September 2026):** [55-study working corpus](corpus_55/STUDY_CORPUS_55.md) and [review notebook](../notebooks/P1_Review_55_Studies.ipynb). The files below retain the original 12-study evidence snapshot.

# P1 literature and dataset evidence pack

Prepared for **Trustworthy Computational Intelligence for Autonomous Telecom Network Management: A Comprehensive Review**, targeting IEEE OJ-COMS.

**Completed on 27 September 2026:** an initial, traceable collection of 12 primary study families, 4 contextual surveys, 3 dataset-provenance records, and 13 linked dataset/experiment resources. Three further records remain pending and two explicit scope exclusions are recorded. Thirteen public PDFs are saved: the 12 primary studies and one dataset-origin paper.

This is a usable starting evidence pack, **not a completed comprehensive or systematic literature review**. The dataset catalogue was derived from the included studies; it was not assembled as a generic list of popular benchmarks.

## Start here

1. [Paper collection](PAPER_COLLECTION.md) — included studies, publication status, evidence locators, appraisal notes and other screening decisions.
2. [Dataset catalogue](DATASET_CATALOGUE.md) — provenance, tasks, access, licensing evidence, capabilities and limitations.
3. [Capabilities and gaps](CAPABILITIES_AND_GAPS.md) — cross-study synthesis and implications for P1.
4. [Search and screening record](SEARCH_AND_SCREENING.md) — exact queries, citation tracing, criteria and limits.
5. [BibTeX references](primary_studies.bib) — 12 primary-study identifiers for reference-manager import.
6. [Structured evidence](evidence.json) — linked paper and dataset records for further analysis.
7. [PDF download manifest](download_manifest.json) — original/resolved URLs, checksums and local paths.

## Main implications for the paper

The strongest organizing question is what evidence supports a trust claim at each management stage. Distinguish prediction and diagnosis from action safety; measured traffic from controller deployment; and multiple studies from independent data sources.

Use the catalogue to write a benchmark-capabilities comparison. Avoid pooling accuracy values across different tasks and conditions. Do not assign an overall dataset “trust score” without justified criteria.

Read P01/P12 for diagnosis and security data, P02/P03 for explainable RAN control, P05/P06 for safety, P04 for generalization, P07/P08/P09 for forecasting and distributed analytics, and P10/P11 for recent preprint directions.

## Local paper files

| Study | PDF |
|---|---|
| P01 TelecomTS | [P01.pdf](papers/P01.pdf) |
| P02 EXPLORA | [P02.pdf](papers/P02.pdf) |
| P03 ColO-RAN | [P03.pdf](papers/P03.pdf) |
| P04 RouteNet-Fermi | [P04.pdf](papers/P04.pdf) |
| P05 SafeSlice | [P05.pdf](papers/P05.pdf) |
| P06 OnSlicing | [P06.pdf](papers/P06.pdf) |
| P07 DeepCog | [P07.pdf](papers/P07.pdf) |
| P08 Federated forecasting | [P08.pdf](papers/P08.pdf) |
| P09 Tubo | [P09.pdf](papers/P09.pdf) |
| P10 Monotone FedNAM | [P10.pdf](papers/P10.pdf) |
| P11 Z2-ACT | [P11.pdf](papers/P11.pdf) |
| P12 5G-NIDD | [P12.pdf](papers/P12.pdf) |
| S01 VR dataset source | [S01.pdf](papers/S01.pdf) |

The bibliography identifies publication status but intentionally omits unverified volume, issue and page fields. Author manuscripts may differ from final publisher versions. PDF download and checksum verification do not replace reading or experimental reproduction.

## Checks and remaining work

Paper/resource ID links, counts, bibliography keys and PDF hashes are checked in `VALIDATION.json`. No dataset was downloaded and no model was trained.

Before submission, expand coverage through database-native searches, complete prior-survey comparisons, broaden classical computational-intelligence and operator-centered evidence, resolve pending entries, and obtain a second screening assessment if available. Keep all new decisions in the same ID-linked record structure.

