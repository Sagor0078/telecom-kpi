# Early radio-link failure prediction with heterogeneous temporal graph models

These Jupyter notebooks train and evaluate models that predict **radio-link failures (RLF)** in a microwave backhaul network one day and five days ahead. They compare heterogeneous temporal graph neural networks with gradient-boosted trees, logistic regression and two simple rules, under a protocol designed to avoid information leakage.

Every notebook is self-contained. It downloads the public data, builds the features, labels, splits and graphs, trains the models, evaluates them and exports the results. All numbers it prints are computed at run time; nothing is pre-filled.

They accompany the manuscript *Leakage-controlled evaluation finds no established benefit of heterogeneous temporal graph learning for early radio-link failure prediction* (Md Sagor Mia and Kok Swee Sim), currently under review.

## Data

The notebooks use Region A of the **Turkcell ITU AI/ML in 5G Challenge 2021** RLF dataset. It contains daily radio-link KPIs, link and site attributes, and observed and forecast weather from nearby stations. It is public at <https://github.com/Turkcell/ITU-AIMLin5GChallenge-2021>. Its terms of use are set by that repository.

You do not need to download anything by hand. With Internet access the notebook fetches both archives from that repository, records their SHA-256 hashes and extracts them. It looks for data in this order:

1. the folder in the `RLF_DATA_DIR` environment variable;
2. `/kaggle/input` (an attached Kaggle dataset);
3. its own download folder.

## Notebooks

### Main experiments

| Notebook | What it trains | Neural models | Seeds |
|---|---|---|---|
| `notebook-htgl.ipynb` | Full protocol: main comparison, ablations, controls, unseen sites, robustness, 2021 windows | `hetero_full`, `hetero_static`, `homo_graph`, `temporal_only`, `temporal_only_pm`, `ctrl_shuffled_edges`, `abl_no_weather`, `abl_no_forecast`, `abl_pos_weighted` | 5 (ablations and controls 3) |
| `notebook-gated-hgt-gru.ipynb` | One architecture with the shared references | `gated_htg_gru` (gated typed-relation model) | 5 |
| `notebook-tgn-daily-memory.ipynb` | One architecture with the shared references | `tgn_daily_memory` (daily-memory model) | 5 |
| `notebooke-hgt-gru.ipynb` | One architecture with the shared references | `hgt_gru` (HGT layers with a GRU) | 5 |

Every notebook also trains the same reference models: gradient boosting (`gbdt`: XGBoost on a GPU, LightGBM on a CPU), logistic regression (`logreg`), a historical failure-rate rule (`hist_rate`) and a fixed risk rule (`risk_rule`).

The three single-architecture notebooks share data handling, splits, features, labels, seeds, evaluation and output format with `notebook-htgl.ipynb`. Their results can therefore be compared directly. The single-architecture notebooks were written for four architectures; the fourth, `deep_hgt_gru`, is not in this folder.

The saved copy of `notebooke-hgt-gru.ipynb` shows outputs only up to section 13.3 (event-level evaluation). Its later cells were not executed in this saved version. The other three main notebooks show the outputs of a complete run.

### Revision runs (`revision/`)

Additional runs added during peer review. Each runs from a copy of a main notebook with one change, and exports its predictions in the same format (see [Outputs](#outputs)).

| Folder | Notebook | Change from the main run |
|---|---|---|
| `hgt-gru-controls-graph/` | `hgt-gru-controls-graph.ipynb` | Trains two HGT+GRU controls: shuffled edges (`hgt_gru__ctrl_shuffled_edges`) and a parameter-matched homogeneous version with no relation types (`hgt_gru__ctrl_homo_pm`) |
| `hgt-gru-controls-capacity/` | `hgt-gru-controls-capacity.ipynb` | Trains two parameter-matched non-graph HGT+GRU controls: no relational layers (`hgt_gru__ctrl_nograph_pm`) and a temporal-only network (`hgt_gru__ctrl_temporal_pm`) |
| `valap-v2-suite/` | `valap-v2-suite.ipynb` | `notebook-htgl.ipynb` with checkpoints and early stopping chosen on validation average precision (`SELECT_METRIC='ap'`) instead of validation log-loss |
| `valap-tgn-daily-memory/` | `valap-tgn-daily-memory.ipynb` | The daily-memory model with selection on validation average precision |
| `valap-hgt-gru/` | `valap-gated-htg-gru.ipynb`, `valap-hgt-gru.ipynb` | The gated and HGT+GRU models with selection on validation average precision |
| `relations-unseen-norm/` | `relations-unseen-norm.ipynb` | `notebook-htgl.ipynb` with relation-wise controls of the full heterogeneous model (no link–link edges; no station–site edges, weather features kept; five fixed-permutation realisations), and the unseen-site experiment repeated with normalisation fitted on the training links only (`<model>__trnorm`) |

The revision notebooks are saved unexecuted; each folder's zip holds the outputs of its run. The one exception is `valap-hgt-gru/notebook-checkpoints-selected-on-valap-c9.ipynb`, the executed copy of the gated-model run. `valap-hgt-gru/` holds two zips: `predictions-gated-hgt-gru-valap.zip` from the gated run and `predictions-hgt-gru-valap.zip` from the HGT+GRU run.

The HGT+GRU controls are split over two notebooks so that each fits in one Kaggle session. Each control has parameters matched to HGT+GRU (83,440) as closely as its design allows.

### Leakage check and inference timing (`revision/checks/`)

`leakage_inference.py` runs on a CPU, from the raw Region A tables. It executes the feature, graph and model cells of `notebooke-hgt-gru.ipynb`, which all notebooks share verbatim, so it tests the code that produced the results.

- **Truncation check:** for each decision day *t*, every raw table is cut to the records dated on or before *t*, the arrays are rebuilt, and every input on days up to *t* is compared with the arrays built from the full archive. This covers each feature family, the 14-day sequence window, the graph snapshots and the normalised model input. A deliberately leaky control feature (next-day unavailable seconds) must be flagged.
- **Inference timing:** forward pass, batch assembly, feature preparation and graph construction per daily snapshot for every model, plus gradient-boosting prediction.

```bash
python revision/checks/leakage_inference.py --data PATH/TO/RegionA --out checks_out --every 1
```

`--data` is the folder holding `rl-kpis.tsv` and the other Region A tables. With `--every 1` (all 708 decision days) the check takes about 1.5 hours on 12 cores and needs about 9 GB of memory. `--skip-timing` and `--skip-leakage` run one part only. The script needs the same Python packages as the notebooks.

## Running a notebook

### On Kaggle (recommended)

1. Create a notebook and import the `.ipynb` file.
2. Settings: **Accelerator → GPU T4 ×2** (one GPU is used) and **Internet → On**.
3. **Save Version → Save & Run All.**

On a GPU the notebook runs the full experiment: 5 seeds, up to 30 epochs, early stopping with patience 6, 500 bootstrap resamples. Finished runs are saved under `runs/`. To resume an interrupted session, attach the output of the previous version as a dataset and run again. With `REUSE_RUNS=True` (the default), finished runs are loaded instead of retrained. The single-architecture notebooks and their revision copies also have an 11-hour soft time budget, after which training stops cleanly between epochs.

Measured training time per seed on one Tesla T4:

| Model | Time per seed |
|---|---|
| Gradient boosting | ≈ 18 s |
| `temporal_only`, `homo_graph`, `hetero_full` | ≈ 50–90 s |
| `gated_htg_gru` | ≈ 11 min |
| `tgn_daily_memory` | ≈ 12 min |
| `hgt_gru` | ≈ 36 min |
| HGT+GRU controls | ≈ 2–3 min (non-graph), ≈ 19 min (homogeneous), ≈ 37 min (shuffled edges) |

Data preparation, evaluation and the bootstrap add to these times.

### Locally

The notebooks also run outside Kaggle and fall back to the CPU when no GPU is present. On a CPU the default is 3 seeds and 12 epochs, and a full run is slow. Useful environment variables:

| Variable | Effect |
|---|---|
| `RLF_DATA_DIR` | Folder holding the extracted data or the downloaded archives |
| `RLF_WORK` | Working folder for data and outputs (default: the current folder) |
| `RLF_FAST=1` | Quick smoke test: 1 seed, 2 epochs, 700 links, 100 bootstrap resamples |
| `RLF_GBDT` | Force `xgboost` or `lightgbm` for gradient boosting |

The recorded runs used Python 3.13, PyTorch 2.11 (CUDA), NumPy 2.1, pandas 2.3, scikit-learn, SciPy, XGBoost 3.4 and LightGBM 4.6. Missing `lightgbm` and `py7zr` packages are installed automatically. The graph models are written in plain PyTorch, so no graph library is needed.

## Protocol in brief

- **Task:** at the end of day *t*, predict whether a link records a failure onset on days *t+1 … t+h*, for *h* = 1 and *h* = 5. Same-day KPIs are never used to predict the same day's label.
- **Features:** 111 link-level features, built only from records dated on or before *t*. These are rolling KPI history, configuration, observed and forecast weather from the three nearest stations, and static attributes. Section 6.2 of each notebook prints the feature-availability ledger.
- **Graph:** daily snapshots with link, site and weather-station nodes and five relation types. Link–site edges are rebuilt each day, because some links change site.
- **Splits:** chronological 60/20/20 split of decision days, with a 5-day purge gap between splits.
- **Evaluation:**
  - average precision (the primary metric), ROC-AUC and Brier score;
  - event-level recall, lead time and false-alert burden at alert budgets calibrated on validation;
  - a paired bootstrap over 7-day blocks.
- **Extra checks** (in `notebook-htgl.ipynb`): an unseen-site split that holds out 20% of sites, input dropout and delay, and four labelled 20-day windows from 2021 as an out-of-time check.

## Outputs

Each run writes to one output folder under `/kaggle/working` or `RLF_WORK`:

- `outputs/` for `notebook-htgl.ipynb` and `outputs_valap/` for its revision copy;
- `outputs_gpu_<model>/` for the single-architecture notebooks;
- `outputs_gpu_<model>_valap/`, `outputs_gpu_hgt_gru_controls_graph/` or `outputs_gpu_hgt_gru_controls_capacity/` for the other revision notebooks.

Each output folder holds:

- `tables/` and `figures/`: every table and figure the notebook prints;
- `runs/`: model checkpoints and per-run training histories;
- `predictions/` and `predictions.zip`: written by the last cell. The zips in `revision/` have this format:

| File | Contents |
|---|---|
| `grids.npz` | Day-level grids per link (failures, observation mask, labels, onsets), split days and masks |
| `pred_<setting>.npz` | For each split: decision indices (link, day), labels (NaN where the horizon is censored) and every model's predictions per seed |
| `pred_oot2021.npz` | Seed-averaged scores on the 2021 windows (`notebook-htgl.ipynb` and its revision copy) |
| `training_info.json` | Per-run training information, including the validation history of every epoch |
| `manifest.json` | Horizons, dates, links, sites, splits, configuration, models per setting, file sizes and SHA-256 hashes, and the self-check result |

Before writing, the export cell recomputes average precision from the exported files for every row of the main results table. It fails if any row differs by more than 10⁻⁹.

## Citation

to be added...
