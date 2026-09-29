# Search and screening record

**Date and cutoff:** 27 September 2026.

## What was performed

A targeted web-assisted literature search, primary-source verification, and selected citation tracing were performed. Search results were followed to publisher pages, author manuscripts, institutional repositories and author/provider dataset releases. No authenticated IEEE Xplore, Scopus or Web of Science database export was performed.

This record lists the exact discovery queries executed, excluding a duplicated batch whose preceding filesystem call timed out before the searches ran. Browser opening and text-finding were also used to inspect the sources linked in the collection.

## Eligibility for this collection

Include a primary study when it concerns telecom/network management or directly enabling analytics, uses computational intelligence or evaluates ML on a telecom dataset, and exposes enough source evidence to identify its evaluation resource. An explicit “trustworthy” label is not mandatory: evidence about generalization, explanations, safety, uncertainty, data locality or reproducibility is relevant.

Surveys are retained as background, dataset-origin papers as provenance, inaccessible relevant candidates as pending, and road-traffic/name-collision results as excluded. Preprints are included with an explicit status label. A future issue date without a verified eligible online-first date is held pending.

## Exact discovery queries

1. `telecom network management trustworthy explainable uncertainty dataset root cause analysis paper`
2. `TelecomTS dataset paper github`
3. `network management explainable artificial intelligence survey datasets autonomous networks`
4. `RouteNet Fermi network modeling paper dataset github`
5. `EXPLORA explaining deep reinforcement learning network slicing dataset paper`
6. `ColO-RAN developing machine learning open RAN dataset paper`
7. `safe reinforcement learning network slicing dataset paper`
8. `"EXPLORA" "O-RAN" paper`
9. `"5G-NIDD" dataset github paper`
10. `"DeepCog" "dataset" paper`
11. `"fuzzy" "self healing" "LTE" dataset paper`
12. `"DeepCog" "Mobile" "Capacity" paper`
13. `"Diagnosis Based on Genetic Fuzzy Algorithms" LTE pdf`
14. `"federated" "network slicing" "dataset" "github" paper`
15. `"uncertainty" "network traffic forecasting" dataset paper`
16. `"Federated Learning for 5G Base Station Traffic Forecasting"`
17. `"Diagnosis Based on Genetic Fuzzy" site:riuma.uma.es`
18. `"ColO-RAN" site:arxiv.org/abs`
19. `"An empirical assessment of ML models for 5G"`
20. `Telecom Italia Trentino dataset Harvard Dataverse Barlacchi 2015`
21. `SNDlib Abilene GEANT traffic matrices download`
22. `"5G-NIDD" "license" Fairdata`
23. `"Virtual Reality Gaming on the Cloud: A Reality Check" github dataset`

## Citation and artifact tracing performed

- P05 reference 12 → S01 → reference 16 → D05 original author release URL.
- P06 section 7.1 → Telecom Italia Trentino traces → provider catalogue and S02.
- P08 paper footnote → original vperifan repository → D09 dataset directory. A third-party derivative repository was not used as the authoritative release.
- P02 artifact statement → author EXPLORA repository → D03.
- P03 author project page → ColO-RAN release → D02; P10 and P11 explicitly reuse this resource.
- P04 → official RouteNet-Fermi repository and experiment directories → D04.
- P01 → author repository and dataset card → D01.
- P12 → author dataset repository → S03 and alternate public DOI route. The DOI endpoint failed to load; it is not marked as a tested download.
- P09 → named traffic matrices and original Abilene host; exact GEANT/CERNET versions remain unresolved.

## Deduplication and accounting

A study family is counted once when an arXiv copy and a published article refer to the same identified work. Both identifiers can be preserved in one record. The 5G-NIDD descriptor S03 is retained as a separate provenance document but does not create a second dataset. No statistical independence is inferred from distinct paper IDs.

Curated ledger: **24 records = 12 included primary study families + 4 background surveys + 3 provenance documents + 3 pending records + 2 scope exclusions.** The 13 resource entries are derived from the 12 included studies.

Search-engine results not promoted to the curated ledger were not exhaustively screened. Therefore no total retrieved count, database recall estimate, exhaustive exclusion count or PRISMA diagram is supplied.

## Verification depth and limitations

Primary records were assessed using abstracts and targeted full-text methods/evaluation sections. This supports scope and dataset extraction, not a completed risk-of-bias assessment of every experiment. Source locators are recorded per entry. Reviewer inferences are kept distinct from author-reported facts. No experiment was reproduced and no model was trained.

Dataset URLs were checked at the level described in each access field. Raw dataset files were not downloaded; formats, licensing, labels and provenance require file-level checks before experimental reuse. Public paper downloads are recorded separately in `download_manifest.json`.

For a formal systematic review, rerun database-native searches, archive complete exports, deduplicate the entire corpus, document all full-text exclusions, and refresh the search before submission. The earlier P1 protocol's 2015 onward window remains a proposed formal search window; this pass does not claim complete coverage of it.

