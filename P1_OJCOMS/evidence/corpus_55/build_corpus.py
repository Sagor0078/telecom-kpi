from pathlib import Path
import json,csv,collections,copy,ast,textwrap
import nbformat
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
old=json.loads((ROOT/'evidence/evidence.json').read_text())
meta=json.loads((OUT/'metadata_verification.json').read_text())
base_themes=['Fault diagnosis and assurance','RAN control and slicing','RAN control and slicing','Routing and network modeling','RAN control and slicing','RAN control and slicing','Traffic forecasting','Traffic forecasting','Traffic forecasting','RAN control and slicing','Configuration and operator assistance','Security and privacy']
base_methods=[['Deep learning','Language models (architecture unverified)'],['DRL','Graph explanations'],['DRL'],['GNN'],['DRL'],['DRL'],['Deep learning'],['Federated learning','Deep learning'],['Deep learning'],['Federated learning','Additive models'],['Transformer / LLM'],['Traditional ML']]
rows=[]
for i,s in enumerate(old['primary_studies']):
 r=copy.deepcopy(s);r.update(theme=base_themes[i],methods=base_methods[i],source_url=s['canonical_url'],authors=s['authors_bibtex'].split(' and '),evaluation=s['evaluation_setting'],trust_relevance=s['trust_focus'],verification_level='Inherited targeted full-text extraction',year_basis='Year retained from original evidence record; see publication status',version_note='One record for the study; see original evidence.json for version provenance',fulltext_appraisal='Incomplete: targeted extraction only',metrics_extraction='Pending harmonized extraction',effect_size=None)
 rows.append(r)
for x in meta:
 assert x.get('title_similarity',0)>.95 and x.get('authors'),x['id']
 d=x['input'];c=x.get('crossref',{});a=x.get('arxiv_meta',{})
 arxiv=a.get('citation_arxiv_id',[''])[0];doi=x.get('doi') or d['doi'] or a.get('citation_doi',[None])[0]
 year=int(d['year']);year_basis='First arXiv submission year; journal publication may be later' if arxiv else 'Publisher-deposited publication year'
 if c: year=c.get('published',{}).get('date-parts',[[year]])[0][0]
 status=('Author manuscript; linked publication DOI provided on arXiv' if doi else 'Author manuscript; publication status not independently confirmed') if arxiv else 'Publisher bibliographic record verified'
 if x['id']=='P38':status='Published, USENIX NSDI 2024';year_basis='Conference year'
 level='Primary abstract / available text screened'
 if x['id'] in ['P53','P54']:level='Bibliographic and topical screening; abstract extraction pending'
 methods=d['methods'].split(';')
 if x['id']=='P54':methods=['Statistical diagnosis']
 r=dict(id=x['id'],title=x['verified_title'],year=year,year_basis=year_basis,authors=x['authors'],authors_bibtex=' and '.join(x['authors']),doi=doi,arxiv_version=arxiv,source_url=d['url'],publication_status=status,theme=d['theme'],methods=methods,evaluation=d['evaluation'],trust_relevance=d['trust_relevance'],verification_level=level,evidence_locator='Primary abstract / available source text; section-level extraction pending',reviewer_caution='Trust relevance is reviewer coding, not a demonstrated guarantee. Extract experimental design, comparators, uncertainty and limitations before synthesis.',version_note='Preprint and linked publication counted once',fulltext_appraisal='Pending',metrics_extraction='Pending harmonized extraction',effect_size=None,dataset_ids=[],checked_on='2026-09-28')
 if x['id']=='P33':r['evaluation']='Simulation and author-reported operational-traffic trace validation; Pareto quality and runtime'
 notes={'P14':'Do not additionally count overlapping arXiv:2110.01261; audit overlap with other RouteNet papers before any evidence pooling.','P31':'Federated networks does not mean federated learning. First online 2021; issue year 2023.','P38':'Data-center study included as transferable management evidence, not a mobile-RAN deployment. Dialogue system does not imply LLM.','P41':'City geography does not turn simulated fault KPIs into operational fault measurements.','P49':'DP-LET does not imply differential privacy.','P51':'Privacy mechanism and privacy-accounting evidence require full-text assessment.','P52':'Separate measured telecom demand from synthetic congestion features.'}
 if x['id'] in notes:r['reviewer_caution']=notes[x['id']]
 rows.append(r)
assert len(rows)==55 and len({r['title'].casefold() for r in rows})==55
assert len({r['id'] for r in rows})==55
assert all(r['year']<=2026 for r in rows)
assert len([r['doi'].lower() for r in rows if r.get('doi')])==len({r['doi'].lower() for r in rows if r.get('doi')})
corpus={'review_title':old['review_title'],'checked_on':'2026-09-28','status':'55-study working corpus; targeted selection, not a completed systematic review','counting_unit':'Distinct study reports; preprint/publication pairs consolidated. Related model generations retained with overlap caution.','primary_studies':rows,'background_records':'Original surveys and dataset provenance sources remain in ../evidence.json and are excluded from 55.'}
(OUT/'corpus_55.json').write_text(json.dumps(corpus,ensure_ascii=False,indent=2))
fields=['id','title','authors','year','year_basis','doi','arxiv_version','source_url','publication_status','theme','methods','evaluation','trust_relevance','verification_level','evidence_locator','reviewer_caution','version_note','fulltext_appraisal','metrics_extraction']
with (OUT/'corpus_55.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for r in rows:w.writerow({k:'; '.join(r[k]) if isinstance(r.get(k),list) else r.get(k,'') for k in fields})
counts=collections.Counter(r['theme'] for r in rows)
intro='''# P1: 55-study working review corpus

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
'''
for t,n in counts.items():intro+=f'| {t} | {n} |\n'
intro+='''
## Suggested reading sequence

Start with EXPLORA (P02), ColO-RAN (P03), RouteNet-Fermi (P04), SafeSlice (P05), OnSlicing (P06), Atlas (P26), NetConfEval (P36), NetAssistant (P38), and genetic-fuzzy diagnosis (P53). Then compare within each task, adding the recent manuscripts as an emerging-evidence layer. This sequence is editorial guidance, not a quality score.

## Study catalogue
'''
for theme in counts:
 intro+=f'\n### {theme}\n\n'
 for r in rows:
  if r['theme']!=theme:continue
  intro+=f"**{r['id']} · {r['year']} · [{r['title']}]({r['source_url']})**  \n"
  intro+=f"Authors: {'; '.join(r['authors'])}.  \nMethods: {', '.join(r['methods'])}.  \nEvaluation: {r['evaluation']}.  \nReview relevance: {r['trust_relevance']}.  \nEvidence depth: {r['verification_level']}.  \nStatus: {r['publication_status']}.\n\n"
intro+='''## What remains before manuscript synthesis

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
'''
(OUT/'STUDY_CORPUS_55.md').write_text(intro)
def esc(s):return str(s).replace('&',r'\&').replace('%',r'\%').replace('_',r'\_')
bibs=[]
for r in rows:
 parts=[f'@misc{{{r["id"]},',f'  title = {{{{{esc(r["title"])}}}}},',f'  author = {{{esc(r["authors_bibtex"])}}},',f'  year = {{{r["year"]}}},',f'  url = {{{r["source_url"]}}},']
 if r.get('doi'):parts.append(f'  doi = {{{r["doi"]}}},')
 if r.get('arxiv_version'):parts.append(f'  eprint = {{{r["arxiv_version"]}}},')
 parts.append(f'  note = {{{esc(r["publication_status"])}}}\n}}');bibs.append('\n'.join(parts))
(OUT/'corpus_55.bib').write_text('\n\n'.join(bibs)+'\n')
extract_fields=['id','title','source_url','fulltext_status','section_page','task','dataset_version','split_and_leakage_controls','baseline','metric_definition','reported_result','uncertainty_seeds','shift_test','safety_violations','explanation_validation','privacy_accounting','runtime_hardware','code_data_access','limitations','reviewer','decision']
with (OUT/'evaluation_extraction_template.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=extract_fields);w.writeheader()
 for r in rows:w.writerow(dict(id=r['id'],title=r['title'],source_url=r['source_url'],fulltext_status=r['fulltext_appraisal']))
# Self-contained notebook: use the curated snapshot, not network requests.
nb=nbformat.v4.new_notebook();cells=[]
def md(s):cells.append(nbformat.v4.new_markdown_cell(textwrap.dedent(s).strip()))
def code(s):
 s=textwrap.dedent(s).strip();ast.parse(s);cells.append(nbformat.v4.new_code_cell(s))
md('''# Trustworthy CI for Autonomous Telecom Network Management
## P1 · Review companion · 55-study working corpus
**Target: IEEE OJ-COMS · Updated 28 September 2026**

This notebook analyzes literature records, not raw telecom measurements. It contains a 55-study bibliography, method taxonomy, descriptive literature EDA, comparative evaluation guidance and exportable figures. No model training or fabricated performance results are used.

**Evidence maturity:** 12 inherited targeted full-text extractions, 41 primary abstract/available-text additions and 2 bibliographic/topical additions awaiting abstract extraction. All need consistent quality appraisal. A target size of 55 does not establish comprehensive or systematic coverage. Preprints and journal versions are counted once; related model generations may still share data or experiments.

Run all cells with Python, pandas, numpy, matplotlib, seaborn and IPython installed. The embedded snapshot makes execution offline and independent of working directory. Figures export to `p1_review_55_outputs` as 300-dpi PNG, SVG and PDF. Numeric figure values describe this selected corpus only.
''')
code('import json\nfrom pathlib import Path\nimport pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nfrom IPython.display import display, Markdown\nSNAPSHOT = json.loads('+repr(json.dumps(corpus,ensure_ascii=False))+')\ndf = pd.DataFrame(SNAPSHOT["primary_studies"])\nassert len(df) == 55 and df.id.is_unique\nOUT = Path("p1_review_55_outputs")\n(OUT / "figures").mkdir(parents=True, exist_ok=True)\n(OUT / "tables").mkdir(exist_ok=True)\nsns.set_theme(style="whitegrid", context="notebook", font_scale=1.05)\nplt.rcParams.update({"figure.dpi": 130, "pdf.fonttype": 42, "svg.fonttype": "none", "axes.spines.top": False, "axes.spines.right": False})\nCOLORS = ["#146A7C", "#D78338", "#6B5895", "#318476", "#AB4F67", "#617B99", "#8F8545"]\ndef savefig(name):\n    fig = plt.gcf()\n    for ext in ["png", "pdf", "svg"]:\n        fig.savefig(OUT / "figures" / f"{name}.{ext}", dpi=300, bbox_inches="tight", facecolor="white")\n    plt.show()\ndisplay(Markdown(f"**{len(df)} study records · {df.theme.nunique()} themes**"))')
md('''### Review questions and coding rules

- Which CI families support monitoring, diagnosis, prediction, decisions and execution?
- What evidence tests generalization, safety, explainability, privacy and operator utility?
- How realistic and reproducible are the evaluations?
- Which comparisons are supportable, and what evidence remains missing?

Method labels are multi-label: GNNs, transformers and DRL are displayed separately from the generic deep-learning tag. Consequently generic DL is **not** the total number of neural studies. A graph explanation is not a GNN. A dialogue assistant is not automatically an LLM. Trust-related labels express relevance, not verified guarantees. The two bibliographic-only additions remain visibly provisional.
''')
code('''counts = df.theme.value_counts().sort_values()
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.barh(counts.index, counts.values, color=COLORS)
for i, value in enumerate(counts): ax.text(value + .15, i, str(value), va="center", weight="bold")
ax.set(xlabel="Selected study records", title="Coverage of the 55-study working corpus", xlim=(0, counts.max()+2))
ax.grid(axis="y", visible=False)
savefig("01_theme_coverage")''')
code('''labels = sorted({m for row in df.methods for m in row})
M = pd.DataFrame({m: df.methods.map(lambda v: int(m in v)) for m in labels}, index=df.index)
counts = M.sum().sort_values()
fig, ax = plt.subplots(figsize=(10, 7))
ax.barh(counts.index, counts.values, color="#146A7C")
for i, value in enumerate(counts): ax.text(value+.1, i, str(value), va="center")
ax.set(xlabel="Study records carrying each tag (overlap allowed)", title="Computational-intelligence method coverage", xlim=(0, counts.max()+2))
ax.grid(axis="y", visible=False)
savefig("02_method_coverage")''')
code('''cross = M.groupby(df.theme).sum()
fig, ax = plt.subplots(figsize=(14, 5))
sns.heatmap(cross, annot=True, fmt="d", cmap="YlGnBu", linewidths=.7, ax=ax, cbar_kws={"label":"Tagged study records"})
ax.set(title="Methods across management themes", xlabel="Method tag", ylabel="")
plt.xticks(rotation=45, ha="right")
savefig("03_theme_method_matrix")''')
code('''short = {"Inherited targeted full-text extraction":"Inherited targeted full-text (not full appraisal)", "Primary abstract / available text screened":"Primary abstract / available text", "Bibliographic and topical screening; abstract extraction pending":"Bibliographic / topical; extraction pending"}
counts = df.verification_level.map(short).value_counts().iloc[::-1]
fig, ax = plt.subplots(figsize=(11, 3.8))
ax.barh(counts.index, counts.values, color=["#D78338", "#6B5895", "#146A7C"])
for i, value in enumerate(counts): ax.text(value+.3, i, str(value), va="center", weight="bold")
ax.set(title="Evidence depth must accompany corpus size", xlabel="Study records", xlim=(0, 46))
ax.grid(axis="y", visible=False)
savefig("04_screening_depth")''')
md('''### Temporal distribution

The following is a descriptive timeline of **recorded reference years**. ArXiv first-submission years, publisher years and inherited dates are identified in the matrix. It is not a field-wide growth trend, and the 2026 period is incomplete.
''')
code('''timeline = pd.crosstab(df.year, df.theme).reindex(range(int(df.year.min()), 2027), fill_value=0)
ax = timeline.plot.bar(stacked=True, figsize=(12, 5), color=COLORS, width=.75)
ax.set(xlabel="Recorded reference year (see year_basis)", ylabel="Selected studies", title="Reference-year distribution within the selected corpus")
ax.legend(title="Theme", bbox_to_anchor=(1.02, 1), loc="upper left", frameon=False)
savefig("05_record_years")''')
md('''### Study-to-method audit

The map below makes every tag inspectable by study ID. A blank cell means **not tagged in this extraction**, not proof that the paper never uses the method. P53–P54 are provisional topical records.
''')
code('''fig, axes = plt.subplots(1, 2, figsize=(17, 11), sharex=True)
for ax, start, end in zip(axes, [0, 28], [28, 55]):
    block = M.iloc[start:end].copy()
    block.index = df.id.iloc[start:end]
    sns.heatmap(block, cmap=["#F0F3F5", "#146A7C"], vmin=0, vmax=1, cbar=False, linewidths=.35, ax=ax)
    ax.set(xlabel="", ylabel="Study ID", title=f"{block.index[0]}–{block.index[-1]}")
    ax.tick_params(axis="y", rotation=0)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=55, ha="right")
fig.suptitle("Auditable multi-label method mapping", y=1.01, fontsize=17)
savefig("06_study_method_audit")''')
md('''### Evaluation framework for critical synthesis

Extract the following evidence from full texts; these are review questions, not results attributed to all studies.

| Family / task | Performance outcomes | Trust and validity checks |
|---|---|---|
| Traditional ML / diagnosis | Macro-F1, precision/recall, false alarms, detection delay | Class imbalance, leakage, unseen faults, calibration, remediation outcomes |
| DL / forecasting | MAE, RMSE, horizon-specific error | Chronological splits, seasonal/geographic shift, uncertainty coverage, provisioning consequences |
| GNN / routing models | Delay/loss error, utilization, routing cost | Unseen topology/size/traffic, shared-data dependence, inference cost |
| DRL / control | Reward, throughput, energy, SLA violations | Worst-case violations, exploration risk, fallback, constraint definitions, seeds |
| Transformer / configuration | Syntax and semantic correctness, intent satisfaction | Unseen vendors, retrieval provenance, execution validation, rollback, hallucination failures |
| Fuzzy / neuro-symbolic | Diagnosis/control quality, rule count | Rule fidelity, coverage, operator comprehension, stability under shift |
| Evolutionary / swarm | Pareto hypervolume, service failures, delay, cost | Constraint feasibility, scalability, repeated-run variance, control deadline |
| Federated methods | Task quality and communication cost | Non-IID clients, poisoning, membership leakage, privacy accounting where claimed |

No cross-task accuracy ranking or pooled effect size is produced. Extract uncertainty and benchmark compatibility before quantitative aggregation.
''')
code('''table = df[["id", "title", "year", "theme", "methods", "evaluation", "trust_relevance", "verification_level", "source_url"]].copy()
table["methods"] = table.methods.map("; ".join)
table.to_csv(OUT / "tables" / "study_matrix_55.csv", index=False)
M.set_axis(df.id).to_csv(OUT / "tables" / "method_coding.csv")
display(table.style.set_properties(**{"text-align":"left"}).hide(axis="index"))''')
md('''### Synthesis directions to develop in the review

**From prediction to operation.** Forecasting and graph-performance models support management decisions, but their predictive evaluations should be distinguished from evidence about executed actions. Compare P04, P07, P13–P15 and P47–P52 within their actual task definitions.

**Safety and interpretability.** Compare the mechanisms in EXPLORA, SafeSlice, OnSlicing, Atlas and DeRAN. Extract whether safety is a modeled constraint, a measured violation rate or a formal guarantee, and whether interpretability is structural or tested with operators.

**Generative configuration and human oversight.** Contrast NetConfEval, Configtrans and INTA with the deployed dialogue workflow of NetAssistant. Separate syntax checks, semantic intent compliance, execution safety and measured operator outcomes. NetAssistant's data-center context is adjacent evidence rather than proof of mobile-network deployment.

**Broader CI.** Use the fuzzy, genetic and swarm studies to compare constraint handling, interpretability and computational burden with neural approaches. Avoid treating an older method as an inferior baseline without a matched experiment.

**Privacy.** Local data retention and federated training alone do not establish privacy. Review attack models, leakage testing and any claimed differential-privacy accounting separately.

These are organizing arguments for full-text synthesis; the corpus currently does not support a definitive ranking of families or a quantified field-wide gap.
''')
md('''### Full bibliography

Each link leads to the examined primary source or its canonical publication record. DOI links identify paired publications where available. Preprint status is recorded explicitly rather than assumed to be peer reviewed.
''')
code('''for r in SNAPSHOT["primary_studies"]:
    authors = "; ".join(r["authors"])
    text = f"**{r['id']} · {r['year']}** — {authors}. [{r['title']}]({r['source_url']}). {r['publication_status']}."
    if r.get("doi"): text += f" [DOI](https://doi.org/{r['doi']})."
    display(Markdown(text))
print("Exported six figures in PNG/PDF/SVG and two tables to", OUT.resolve())''')
nb.cells=cells;nb.metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python','version':'3'}}
nbformat.validate(nb)
nbformat.write(nb,ROOT/'notebooks/P1_Review_55_Studies.ipynb')
print('Created',len(rows),'study records and',len(cells),'notebook cells')
print(dict(counts))
