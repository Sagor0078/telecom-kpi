# P1 Review protocol and OJ COMS submission checklist

**Paper:** Trustworthy Computational Intelligence for Autonomous Telecom Network Management: A Comprehensive Review  
**Prepared:** 27 September 2026

## Review design

Use a systematic mapping and critical narrative synthesis. A statistical meta-analysis should be attempted only for genuinely comparable tasks, datasets, outcomes, and evaluation protocols. A large bibliography alone does not establish comprehensive coverage.

Proposed main search window: January 2015 to the actual final search date, supplemented by earlier foundational works. Justify the starting year after the pilot search and refresh the search shortly before submission. Record language and access restrictions as potential sources of bias.

## Search sources and query families

Search IEEE Xplore, ACM Digital Library, and available multidisciplinary citation databases such as Scopus or Web of Science. Use backward and forward citation chasing to find missed work. Search arXiv separately for emerging work, and mark preprints as non-peer-reviewed. Search official standards repositories separately because specifications serve a different evidentiary role from experiments.

Start with three concept blocks and adapt syntax to each database:

**Network context**

```
("telecom*" OR "communication network*" OR "mobile network*"
 OR "cellular network*" OR "O-RAN" OR "network slicing")
```

**Management and autonomy**

```
("network management" OR "network automation" OR "autonomous network*"
 OR "zero-touch" OR "self-healing" OR "root cause analysis"
 OR "resource allocation" OR "service assurance" OR "intent-based")
```

**Intelligence methods**

```
("computational intelligence" OR "machine learning" OR "deep learning"
 OR "reinforcement learning" OR "fuzzy" OR "evolutionary"
 OR "swarm" OR "graph neural" OR "large language model*" OR "agentic")
```

Combine the three blocks for the broad search. Run targeted searches with trust terms such as explainability, uncertainty, calibration, safety, robustness, privacy, fairness, accountability, and human oversight. Requiring an explicit trust term in every query risks missing relevant technical work that uses different terminology. Record full queries, filters, search dates, hit counts, and exported files.

## Selection procedure

1. Merge exports and deduplicate by DOI, then by normalized title and authors. Link conference, preprint, and journal versions to avoid double-counting results.
2. Pilot title and abstract screening on a small batch and refine ambiguous eligibility rules.
3. Screen titles and abstracts, then assess full texts. Record a specific reason for every full-text exclusion.
4. Where staffing permits, use independent reviewers and reconcile disagreements. Report the actual process if only one reviewer participates.
5. Add citation-chasing records through the same screening procedure.
6. Publish a flow diagram with the actual counts and preserve an auditable selection log.

Include studies with a clear telecom-management task and a relevant computational-intelligence method. Code whether trust is explicitly evaluated, only discussed, or absent. The absence of trust evaluation can be informative in a mapping study, provided this rule is specified in advance.

Exclude duplicate reports, inaccessible records whose eligibility cannot be determined, purely promotional descriptions, and studies outside the defined scope. Retain standards and prior surveys in separate supporting collections. Do not treat their assertions as experimental performance evidence.

## Extraction template

Create one record per study, with separate linked records for materially different experiments:

- Bibliographic ID, DOI or stable URL, year, publication status, and version relationship.
- Network domain, management task, intended autonomy, and decision timescale.
- Method family, training regime, model inputs and outputs, and action interface.
- Trust dimension, operational definition, mechanism, and supporting measurement.
- Dataset origin, scale, split procedure, leakage controls, and availability.
- Evaluation setting: conceptual, offline, simulation, emulation, testbed, or operational.
- Baselines, ablations, repeated runs, confidence intervals, and effect sizes if available.
- Shift or attack conditions, safety constraints, human intervention, and rollback.
- Network outcomes such as service-level violations, recovery time, throughput, and energy.
- Compute, latency, signaling cost, code access, and reproducibility limitations.
- Authors' stated limitations, reviewers' evidence notes, and unresolved ambiguities.

Use “not reported” when information is missing. Never infer operational deployment from a realistic-looking architecture diagram or dataset name.

## Quality appraisal and synthesis

Assess each study for task clarity, data validity, fair baselines, leakage prevention, relevance of trust measurements, uncertainty reporting, reproducibility, and deployment realism. Use a documented ordinal rubric such as absent, partial, or adequate, with written justification. Keep the dimension ratings visible instead of relying on an unexplained aggregate score.

Synthesize by research question and management task. Compare outcomes only when their units and experimental conditions align. A result measured on different traffic, topology, hardware, or failure severity cannot be ranked reliably using a headline percentage alone.

Report both supporting and conflicting evidence. Distinguish a mathematically established property under stated assumptions from an empirical observation and from an untested claim. Derive the research agenda from the extraction matrix; avoid declaring a topic unexplored solely because it was absent from one search.

## Journal requirements verified on 27 September 2026

OJ-COMS considers surveys and tutorials. It has no page limit; manuscripts over 25 pages are categorized as Long Survey Papers, while those at or below 25 pages use Original Manuscripts. Published review-process due dates are not guarantees of an editorial decision. [1]

The listed 2026 APC is US$2,160, payable after acceptance. Confirm applicable discounts, institutional coverage, and the submission-year rate before budgeting. [1]

Use the IEEE Open Journals template and submit the manuscript PDF through the OJ-COMS portal. The guidance requires a graphical abstract for peer review and again with final files, individual figure files, and ORCIDs for all authors. [1]

## Author preparation checklist

- [ ] Complete the search, screening, extraction, and synthesis before writing final findings.
- [ ] Support the novelty statement with a comparison against recent surveys.
- [ ] Confirm every citation and bibliographic field against the original source.
- [ ] Use the current IEEE Open Journals Word or LaTeX template.
- [ ] Prepare the manuscript PDF and inspect all figures and equations.
- [ ] Prepare a graphical abstract and separate figure files.
- [ ] Confirm author order, affiliations, contributions, and ORCIDs.
- [ ] Prepare data/code availability statements and permitted supplementary review materials.
- [ ] Check the current IEEE AI-use policy linked by the journal and disclose applicable assistance.
- [ ] Confirm originality, related-paper disclosures, and any previous rejection disclosures required by journal policy.
- [ ] Select the category corresponding to the formatted page count.
- [ ] Confirm APC funding and any discount eligibility.
- [ ] Prepare a cover letter explaining scope fit and the verified review contribution.
- [ ] Refresh journal guidance and portal requirements immediately before submission.

## Cover letter scaffold

Dear Editor,

Please consider our manuscript, “Trustworthy Computational Intelligence for Autonomous Telecom Network Management: A Comprehensive Review,” for publication in the IEEE Open Journal of the Communications Society.

The manuscript examines [verified scope] through [completed review method]. Its main contributions are [specific taxonomy], [evidence-based comparison], and [supported research agenda]. Relative to the closest existing surveys, it adds [demonstrated distinction]. The work aligns with the journal's coverage of network and service management and intelligent communications systems.

[Insert accurate statements about originality, concurrent submission, related publications, previous decisions where disclosure is required, funding, conflicts, and applicable AI assistance.]

Sincerely,
[Corresponding author and contact details]

Replace all brackets with verified information before use. No author declarations have been assumed or submitted.

## Official links

[1] OJ-COMS policies and guidelines: https://www.comsoc.org/publications/journals/ieee-ojcoms/policies-guidelines

Journal overview: https://www.comsoc.org/publications/journals/ieee-ojcoms

Submission portal: https://ieee.atyponrex.com/dashboard?siteName=oj-coms

Use the template and AI-policy links on the official guidelines page to reach the current versions.
