"""Reviewer comments 1 and 13: truncation leakage check and end-to-end CPU inference timing.

The script executes the feature, graph and model cells of the executed pipeline notebook
(the code shared by every notebook of the study), so the checks test the code that produced
the published results, not a re-implementation.

Comment 1 (leakage). For each cutoff day t*, every raw table is truncated to the records dated on
or before t* (KPI rows dated <= t*, hourly weather readings before t*+1, forecasts issued <= t*),
the arrays are rebuilt with the unchanged pipeline, and every input on days <= t* is compared with
the arrays built from the full archive. A difference would mean that an input on or before t*
depends on a record dated after t*. The comparison covers the raw feature arrays of every family,
the normalised model-input batch of day t* (sequence window, tabular features with missing flags,
categorical codes, site and station inputs) and the 14 daily graph snapshots that the snapshot
models read for a decision on t*. A positive control (a deliberately leaky feature: next-day log
unavailable seconds) must be flagged at every cutoff.

Comment 13 (inference). On this CPU, for every model of Table 10: the forward pass per daily
snapshot (untrained weights; the cost does not depend on the weight values), feature preparation
and graph construction (amortised over the archive, and recomputed from scratch at decision time
for one cutoff), and gradient-boosting prediction.

Usage (about 1.5 h on 12 CPU cores with --every 1; needs about 9 GB of memory):
  python leakage_inference.py --data DIR_WITH_rl-kpis.tsv --out OUTDIR [--every 1] [--notebook NOTEBOOK.ipynb]
"""
import argparse, ast, gc, json, os, platform, resource, sys, time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
# the HGT+GRU notebook; its feature, graph and model cells are shared verbatim by every notebook of the study
_CANDIDATES = [ROOT / 'source/trained/notebook2c39157e0e-v3-hgt-gru.ipynb', ROOT / 'notebooke-hgt-gru.ipynb']
NOTEBOOK = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])


def rss_gb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 ** 2


def load_cells(nb_path):
    nb = json.loads(Path(nb_path).read_text())
    return {i: ''.join(c['source']) for i, c in enumerate(nb['cells']) if c['cell_type'] == 'code'}


def defs_only(src):
    """Keep imports, function/class definitions and module-level constants; drop executed statements."""
    tree = ast.parse(src)
    keep = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom))
            or (isinstance(n, ast.Assign) and all(isinstance(t, ast.Name) and t.id.isupper() for t in n.targets)
                and not any(isinstance(x, ast.Call) for x in ast.walk(n.value)))]
    return ast.unparse(ast.Module(body=keep, type_ignores=[]))


def same(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape: return False
    if a.dtype.kind == 'f' or b.dtype.kind == 'f':
        return bool(np.array_equal(a, b, equal_nan=True))
    return bool(np.array_equal(a, b))


def n_diff(a, b):
    """Number of differing cells (NaN == NaN)."""
    a, b = np.asarray(a), np.asarray(b)
    if a.dtype.kind == 'f' or b.dtype.kind == 'f':
        both_nan = np.isnan(a) & np.isnan(b)
        return int((~((a == b) | both_nan)).sum())
    return int((a != b).sum())


def flatten_batch(b, prefix=''):
    """Recursively flatten a model batch (dicts, lists, tuples of tensors) into name -> numpy."""
    import torch
    out = {}
    if isinstance(b, dict):
        for k in sorted(b, key=str):
            out.update(flatten_batch(b[k], f'{prefix}/{k}'))
    elif isinstance(b, (list, tuple)):
        for j, v in enumerate(b):
            out.update(flatten_batch(v, f'{prefix}[{j}]'))
    elif isinstance(b, torch.Tensor):
        out[prefix] = b.detach().cpu().numpy()
    elif b is None:
        pass
    else:
        out[prefix] = np.asarray(b)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True, help='folder containing rl-kpis.tsv and the other Region A tables')
    ap.add_argument('--out', required=True)
    ap.add_argument('--notebook', default=None, help='pipeline notebook (default: the HGT+GRU notebook)')
    ap.add_argument('--work', default=None, help='scratch folder for the notebook outputs')
    ap.add_argument('--every', type=int, default=7, help='cutoff spacing in decision days')
    ap.add_argument('--max-cutoffs', type=int, default=None)
    ap.add_argument('--only', type=int, nargs='*', default=None, help='explicit cutoff day indices (testing)')
    ap.add_argument('--time-days', type=int, default=20, help='test days per model for the forward-pass timing')
    ap.add_argument('--skip-leakage', action='store_true')
    ap.add_argument('--skip-timing', action='store_true')
    args = ap.parse_args()

    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    work = Path(args.work or (out / '_work')); work.mkdir(parents=True, exist_ok=True)
    os.environ.update(RLF_DATA_DIR=str(Path(args.data).resolve()), RLF_WORK=str(work.resolve()),
                      MPLBACKEND='Agg', RLF_GBDT='xgboost', RLF_DEVICE='cpu')
    import matplotlib; matplotlib.use('Agg')
    import pandas as pd
    import torch

    global NOTEBOOK
    if args.notebook: NOTEBOOK = Path(args.notebook).resolve()
    cells = load_cells(NOTEBOOK)
    ns = {'__name__': '__rlf__'}

    def run(i, defs=False):
        t0 = time.time()
        exec(compile(defs_only(cells[i]) if defs else cells[i], f'<cell {i}>', 'exec'), ns)
        print(f'[cell {i}{" defs" if defs else ""}] {time.time() - t0:.1f}s | peak RSS {rss_gb():.1f} GB', flush=True)
        return time.time() - t0

    # configuration, data, arrays, splits, edges, tensors, models (no training cells are executed)
    run(2)
    ns['CONFIG'].update(RUN_2021=False, REQUIRE_GPU=False)
    ns['plt'].show = lambda *a, **k: ns['plt'].close('all')
    run(6); run(8)
    ns['k'] = ns['TR']['kpi']          # as set by the (skipped) dataset-card cell 10
    run(21); run(23)                  # cell 21 defines DIST (distance matrix)
    t_build = run(25)                 # REG = build_region(TR)  (full archive, all days)
    ns['ft_i'] = {n_: j for j, n_ in enumerate(ns['REG']['ft_names'])}   # as set by the (skipped) EDA cell 29
    run(31); run(35); run(37, defs=True)
    t_edges = run(41)                 # EDGES for every day
    t_tens = run(43)                  # TENS, NORM_STATS
    run(44); run(46)                  # model classes, BASE_CFG (definitions only in these cells)

    g = ns
    REG, TR, N, T, H = g['REG'], g['TR'], g['N'], g['T'], g['H']
    dates = REG['dates']; L = g['CONFIG']['SEQ_LEN']
    MASK = g['MASK']; decision_mask = MASK['train'] | MASK['val'] | MASK['test']
    split_of = {}
    for s, d in g['SPLITS'].items():
        for t in d: split_of[int(t)] = s

    # model configurations of Table 10
    BASE = g['BASE_CFG']
    full_params = g['n_params'](g['build_model'](BASE, g['model_dims'](g['TENS'], BASE)))
    comp = g['comparison_variants']()
    MODELS = [('Temporal-only', dict(BASE, graph=False)),
              ('Homogeneous graph', dict(BASE, hetero=False)),
              ('Hetero. full', dict(BASE)),
              ('Gated typed-relation', comp['gated_htg_gru']),
              ('Daily memory', comp['tgn_daily_memory']),
              ('HGT+GRU', comp['hgt_gru'])]
    env = dict(python=sys.version.split()[0], torch=torch.__version__, numpy=np.__version__, pandas=pd.__version__,
               platform=platform.platform(), processor=platform.processor(), cpu_count=os.cpu_count(),
               torch_threads=torch.get_num_threads(), notebook=NOTEBOOK.name,
               links=int(N), days=int(T), full_hetero_params=int(full_params))
    try:
        env['cpu_model'] = next(l.split(':', 1)[1].strip() for l in open('/proc/cpuinfo') if l.startswith('model name'))
    except Exception:
        pass
    (out / 'environment.json').write_text(json.dumps(env, indent=1))
    print(json.dumps(env, indent=1), flush=True)

    # ------------------------------------------------------------------ comment 1: truncation check
    def truncated_tables(tstar):
        d = dates[tstar]
        t = dict(TR)
        t['kpi'] = TR['kpi'][TR['kpi'].datetime <= d]
        t['met_real'] = TR['met_real'][TR['met_real'].datetime < d + pd.Timedelta(days=1)]
        t['met_fc'] = TR['met_fc'][TR['met_fc'].datetime <= d]
        return t

    ft_i = g['ft_i']; P0 = g['P0']

    def rebuild(ts):
        """build_region on the truncated archive, then the training-prior update of cell 35, exactly as in the pipeline."""
        rt = g['build_region'](truncated_tables(ts))
        rt['FT'][..., ft_i['hist_rate_smoothed']] = (rt['FT'][..., ft_i['cum_rlf']] + P0 * 30) / (rt['FT'][..., ft_i['cum_obs_days']] + 30)
        return rt

    TIME_KEYS = ['X', 'R', 'OBS', 'C', 'SI', 'CONN', 'W', 'W_roll', 'WS', 'WS_roll', 'FC', 'FCS', 'FT', 'Y', 'ONSET']

    def window(reg, ts):
        """The days a decision on ts reads (ts-L+1 .. ts), as a smaller region; returns (region, index of ts)."""
        a = max(0, ts - L + 1)
        w = {k_: v for k_, v in reg.items() if k_ not in TIME_KEYS}
        for k_ in TIME_KEYS:
            if k_ in reg: w[k_] = reg[k_][:, a:ts + 1]
        w['dates'] = reg['dates'][a:ts + 1]; w['T'] = ts + 1 - a
        return w, ts - a

    def leaky_feature(reg):   # positive control: next-day log unavailable seconds (uses day t+1)
        x = reg['X'][..., g['RAW_COLS'].index('unavail_second')]
        f = np.full_like(x, np.nan); f[:, :-1] = x[:, 1:]
        return f

    if not args.skip_leakage:
        all_days = np.unique(np.concatenate([g['TRAIN_DAYS'], g['VAL_DAYS'], g['TEST_DAYS']]))
        cut = list(all_days[::args.every])
        for s, d in g['SPLITS'].items():          # always include the first and last day of each split
            cut += [int(d[0]), int(d[-1])]
        cut = sorted(set(int(c) for c in cut))
        if args.only: cut = [c for c in cut if c in set(args.only)] or list(args.only)
        if args.max_cutoffs: cut = cut[:args.max_cutoffs]
        print(f'{len(cut)} cutoffs from {dates[cut[0]].date()} to {dates[cut[-1]].date()}', flush=True)

        S_FULL = g['seq_array'](REG)
        groups = REG['ft_groups']; fam_names = list(dict.fromkeys(groups))
        snap_cfg = comp['hgt_gru']
        rows, batch_rows = [], []
        for c_i, ts in enumerate(cut):
            t0 = time.time()
            rt = rebuild(ts)
            t_rebuild = time.time() - t0
            Tp = rt['T']
            assert Tp == ts + 1 and rt['dates'][0] == dates[0], (Tp, ts)
            dec = decision_mask[:, ts]
            r = dict(cutoff=str(dates[ts].date()), t=ts, split=split_of.get(ts, ''), decisions=int(dec.sum()),
                     links=int(N), rebuild_s=round(t_rebuild, 2))
            # raw arrays, all days <= t*: the whole prefix must be unchanged
            for name in ['X', 'R', 'OBS', 'C', 'SI', 'CONN', 'W', 'W_roll', 'WS', 'WS_roll', 'FC', 'FCS']:
                r[f'diff_{name}_prefix'] = n_diff(REG[name][:, :Tp], rt[name])
            for fam in fam_names:
                j = np.nonzero(groups == fam)[0]
                r[f'diff_ft_{fam}_prefix'] = n_diff(REG['FT'][:, :Tp][..., j], rt['FT'][..., j])
                r[f'diff_ft_{fam}_day'] = n_diff(REG['FT'][:, ts][:, j], rt['FT'][:, ts][:, j])
            S_full = S_FULL[:, max(0, ts - L + 1):ts + 1]
            S_tr = g['seq_array'](rt)[:, max(0, ts - L + 1):ts + 1]
            r['diff_seq_window'] = n_diff(S_full, S_tr); del S_full, S_tr
            # graph snapshots of the 14 days a snapshot model reads for a decision on t*
            ed = 0; ne = 0
            for u in range(max(0, ts - L + 1), ts + 1):
                Ef, Et = g['day_edges'](REG, u), g['day_edges'](rt, u)
                ed += int(set(Ef) != set(Et))
                for rel in Ef:
                    if rel in Et:
                        ne += len(Ef[rel][0])
                        ed += sum(int(not same(a.numpy(), b.numpy())) for a, b in zip(Ef[rel], Et[rel]))
            r['graph_snapshots'] = ts + 1 - max(0, ts - L + 1); r['graph_edges'] = ne; r['diff_graph'] = ed
            # positive control
            lf, lt = leaky_feature(REG)[:, :Tp], leaky_feature(rt)
            r['control_leaky_flagged_links'] = int(n_diff(lf[:, ts], lt[:, ts]))
            # normalised model inputs of day t* (legacy batch and snapshot-model batch), full vs truncated
            rw, tw = window(rt, ts); rw = {k_: (v.copy() if isinstance(v, np.ndarray) else v) for k_, v in rw.items()}
            del rt; gc.collect()
            TT_tr, _ = g['make_tensors'](rw, g['NORM_STATS'])
            for label, cfg in [('legacy', BASE), ('snapshot', snap_cfg)]:
                bf = flatten_batch(g['decision_batch'](g['TENS'], REG, [ts], cfg, cache=None))
                bt = flatten_batch(g['decision_batch'](TT_tr, rw, [tw], cfg, cache=None))
                keys_ok = set(bf) == set(bt)
                nd = sum(n_diff(bf[k], bt[k]) for k in bf if k in bt)
                ncell = sum(v.size for v in bf.values())
                r[f'batch_{label}_tensors'] = len(bf); r[f'batch_{label}_cells'] = int(ncell)
                r[f'diff_batch_{label}'] = int(nd + (0 if keys_ok else 1))
                del bf, bt
            del TT_tr, rw; gc.collect()
            rows.append(r)
            diffs = sum(v for k, v in r.items() if k.startswith('diff_'))
            print(f'[{c_i + 1}/{len(cut)}] {r["cutoff"]} ({r["split"]}) decisions={r["decisions"]} '
                  f'diffs={diffs} control_flagged={r["control_leaky_flagged_links"]} '
                  f'rebuild={t_rebuild:.1f}s total={time.time() - t0:.1f}s | peak RSS {rss_gb():.1f} GB', flush=True)
            pd.DataFrame(rows).to_csv(out / 'leakage_truncation_cutoffs.csv', index=False)

        df = pd.DataFrame(rows)
        fam_map = [
            ('Current link state', ['diff_ft_link_now_prefix', 'diff_X_prefix', 'diff_OBS_prefix', 'diff_R_prefix']),
            ('Link history', ['diff_ft_link_hist_prefix']),
            ('Configuration', ['diff_C_prefix']),
            ('Observed weather', ['diff_ft_weather_obs_prefix', 'diff_W_prefix', 'diff_W_roll_prefix', 'diff_WS_prefix', 'diff_WS_roll_prefix']),
            ('Weather forecast', ['diff_ft_weather_fc_prefix', 'diff_FC_prefix', 'diff_FCS_prefix']),
            ('Static and site', ['diff_ft_static_prefix', 'diff_SI_prefix']),
            ('Calendar', ['diff_ft_calendar_prefix']),
            ('Sequence inputs', ['diff_seq_window']),
            ('Graph snapshots', ['diff_SI_prefix', 'diff_CONN_prefix', 'diff_graph']),
            ('Model-input batch (day t*)', ['diff_batch_legacy', 'diff_batch_snapshot']),
            ('Positive control (next-day feature)', []),
        ]
        summ = []
        for fam, cols in fam_map:
            if fam.startswith('Positive'):
                summ.append(dict(family=fam, cutoffs=len(df), decisions=int(df.decisions.sum()),
                                 differing_cells=int(df.control_leaky_flagged_links.sum()),
                                 cutoffs_flagged=int((df.control_leaky_flagged_links > 0).sum())))
                continue
            cols = [c for c in cols if c in df]
            summ.append(dict(family=fam, cutoffs=len(df), decisions=int(df.decisions.sum()),
                             differing_cells=int(df[cols].sum().sum()),
                             cutoffs_flagged=int((df[cols].sum(1) > 0).sum())))
        summ = pd.DataFrame(summ)
        summ.to_csv(out / 'leakage_truncation_summary.csv', index=False)
        print(summ.to_string(index=False), flush=True)
        (out / 'leakage_truncation_meta.json').write_text(json.dumps(dict(
            cutoffs=len(df), every=args.every, first=df.cutoff.iloc[0], last=df.cutoff.iloc[-1],
            decisions=int(df.decisions.sum()), by_split=df.groupby('split').decisions.agg(['size', 'sum']).to_dict(),
            graph_snapshots=int(df.graph_snapshots.sum()), graph_edges=int(df.graph_edges.sum()),
            batch_cells_legacy=int(df.batch_legacy_cells.sum()), batch_cells_snapshot=int(df.batch_snapshot_cells.sum()),
            rebuild_s_median=float(df.rebuild_s.median()), rebuild_s_max=float(df.rebuild_s.max()),
            control_cutoffs_flagged=int((df.control_leaky_flagged_links > 0).sum()),
            all_diffs_zero=bool(df[[c for c in df if c.startswith('diff_')]].sum().sum() == 0)), indent=1))

    # ------------------------------------------------------------------ comment 13: inference timing
    if not args.skip_timing:
        test_days = [int(t) for t in g['TEST_DAYS'] if MASK['test'][:, t].any()][:args.time_days]
        trows = []
        # shared preparation costs
        prep = dict(build_region_all_days_s=t_build, edges_all_days_s=t_edges, tensors_all_days_s=t_tens, days=int(T))
        # decision-time recompute for one cutoff: rebuild from the archive truncated at t, then tensors and edges
        ts = test_days[-1]
        t0 = time.time(); rt = rebuild(ts); t_rb = time.time() - t0
        rw, tw = window(rt, ts); rw = {k_: (v.copy() if isinstance(v, np.ndarray) else v) for k_, v in rw.items()}
        del rt; gc.collect()
        t0 = time.time(); TT_tr, _ = g['make_tensors'](rw, g['NORM_STATS']); t_tt = time.time() - t0
        t0 = time.time(); _ = [g['day_edges'](rw, u) for u in range(rw['T'])]; t_e14 = time.time() - t0
        t0 = time.time(); _ = g['day_edges'](rw, tw); t_e1 = time.time() - t0
        prep.update(recompute_cutoff=str(dates[ts].date()), recompute_build_region_s=t_rb, recompute_tensors_14days_s=t_tt,
                    recompute_edges_1day_s=t_e1, recompute_edges_14days_s=t_e14)
        del rw, TT_tr; gc.collect()
        (out / 'inference_preparation.json').write_text(json.dumps(prep, indent=1))
        print(json.dumps(prep, indent=1), flush=True)

        torch.manual_seed(0)
        for name, cfg in MODELS:
            model = g['build_model'](cfg, g['model_dims'](g['TENS'], cfg)).to(g['DEVICE']).eval()
            P = g['n_params'](model)
            M = MASK['test']
            # warm-up on two days, then time day by day (one daily snapshot per call)
            with torch.no_grad():
                for t in test_days[:2]:
                    model(g['decision_batch'](g['TENS'], REG, [t], cfg, cache=g['EDGES']))
                ts_batch, ts_fwd = [], []
                for t in test_days:
                    t0 = time.perf_counter(); b = g['decision_batch'](g['TENS'], REG, [t], cfg, cache=g['EDGES'])
                    t1 = time.perf_counter(); model(b); t2 = time.perf_counter()
                    ts_batch.append(t1 - t0); ts_fwd.append(t2 - t1)
                # the published protocol: predict_days over the same days (batching as in Table 10)
                t0 = time.perf_counter(); g['predict_days'](model, g['TENS'], REG, test_days, cfg, M, cache=g['EDGES'])
                pd_ms = 1000 * (time.perf_counter() - t0) / len(test_days)
            trows.append(dict(model=name, params=P, days=len(test_days),
                              batch_ms=1000 * float(np.median(ts_batch)), forward_ms=1000 * float(np.median(ts_fwd)),
                              batch_plus_forward_ms=1000 * float(np.median(np.add(ts_batch, ts_fwd))),
                              predict_days_ms=pd_ms))
            print(trows[-1], flush=True)
            del model; gc.collect()

        # gradient boosting: train one seed on this CPU (XGBoost hist, as on Kaggle but CPU), then time prediction
        t0 = time.time()
        store = {}
        g['run_tabular']('timing', REG, g['SMP']['train'], g['SMP']['val'], {}, [0], store=store)
        t_train = time.time() - t0
        boosters, fnames = store[('timing', 'gbdt', 0)]
        tb, tp = [], []
        for t in test_days[:2] + test_days:
            i = np.nonzero(M[:, t])[0]; smp = (i, np.full(len(i), t))
            t0 = time.perf_counter(); Xd, _ = g['tab_matrix'](REG, smp); t1 = time.perf_counter()
            _ = [b.predict(Xd) for b in boosters]; t2 = time.perf_counter()
            tb.append(t1 - t0); tp.append(t2 - t1)
        tb, tp = tb[2:], tp[2:]
        trows.append(dict(model='Gradient boosting', params=None, days=len(test_days), batch_ms=1000 * float(np.median(tb)),
                          forward_ms=1000 * float(np.median(tp)), batch_plus_forward_ms=1000 * float(np.median(np.add(tb, tp))),
                          predict_days_ms=None, train_s_cpu=t_train, trees=[b.best_iteration for b in boosters],
                          backend=g['CONFIG']['GBDT_BACKEND']))
        print(trows[-1], flush=True)
        pd.DataFrame(trows).to_csv(out / 'inference_cpu.csv', index=False)


if __name__ == '__main__':
    main()
