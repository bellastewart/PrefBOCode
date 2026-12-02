"""a3: pre-registered held-out analysis of ours_v3_knownS (notes/26 sections 0.5 + 9, notes/29 addendum), then exploratory.
Input: runs.csv / logs_meta.csv (a1, rescored), cell_structure.csv (a2). Output: a3_analysis.out + CSVs.
Regret in multiples of s, at 100 comparisons unless stated. SE = sd/sqrt(n) (paired differences: sd of the per-seed diff).
Exact one-sided Wilcoxon signed-rank (scipy, method='exact'); Holm over problems."""
import sys, json, numpy as np, pandas as pd
from scipy.stats import wilcoxon
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout'
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40); pd.set_option('display.max_rows', 500)
R = pd.read_csv(f'{OUT}/runs.csv'); M = pd.read_csv(f'{OUT}/logs_meta.csv'); ST = pd.read_csv(f'{OUT}/cell_structure.csv')
fz = json.load(open('/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json'))
# --- RESCORING (brief item 1: negative regret => wrong optimum). Cells where a1b found U above the cached u_opt get the new
# optimum: regret += improvement; parts re-split against the new x*. Applies to every directory incl. suite_breadth / v5_R3_dev.
OC = pd.read_csv(f'{OUT}/optimum_check.csv'); OC['lift_d'] = OC.lift_d.fillna('').astype(str).str.replace('.0', '', regex=False)
R['lift_d'] = R.lift_d.fillna('').astype(str).str.replace('.0', '', regex=False)
RESC = OC[OC.improvement_s > 1e-6]
if len(RESC):
    sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3'); import torch
    from pmpbo.task import Task, TaskConfig
    for _, o in RESC.iterrows():
        T = Task(TaskConfig(problem=o.problem, g=o.g, a='bump', a_coords=(0, 1, 2), lam=o.lam, lift_d=int(o.lift_d) if o.lift_d else None, target_err=0.3))
        old = [json.loads(l) for l in [None]] if False else None
        msk = (R.problem == o.problem) & (R.g == o.g) & (np.isclose(R.lam, o.lam)) & (R.lift_d == o.lift_d)
        # old split reference: gh_old_opt - gh(x) = gh_part ; new part = gh_part + (gh_new_opt - gh_old_opt)/s
        # gh_old_opt recovered from any row: gh_old_opt = gh(x) + gh_part*s ; use U_at_cached = gh_old_opt + a_old_opt
        xo_new = torch.tensor(json.loads(o.x_new)).double()[None]
        # recover old optimum parts from the K1/K3 log's x_opt
        import glob as _g
        f = [p for p in _g.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_*knownS/*.json') if f"{o.problem}_{o.g}_bump_lam{o.lam:g}_" in p][0]
        xo_old = torch.tensor(json.load(open(f))['x_opt']).double()[None]
        with torch.no_grad():
            dgh = (float(T.g(T.h(xo_new))) - float(T.g(T.h(xo_old)))) / o.s; da = (float(T.a(xo_new)) - float(T.a(xo_old))) / o.s
        R.loc[msk, 'gh'] += dgh; R.loc[msk, 'a'] += da; R.loc[msk, 'regret'] += o.improvement_s
        print(f'RESCORED {o.problem} {o.g} lam={o.lam} lift={o.lift_d or "native"}: +{o.improvement_s:.4f} s to every regret ({msk.sum()} rows; parts +{dgh:.3f} / +{da:.3f}); min regret now {R.loc[msk, "regret"].min():.4f}')
R.to_csv(f'{OUT}/runs_rescored.csv', index=False)
HO = {(c['problem'], c['d']): c for c in fz['heldout_cells']}
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']  # dimension-test problems
HD = R[R.dir.isin(['v5_heldout_knownS', 'v5_heldout_knownS_baselines'])].copy()
HD = HD[[(p, d) in HO and HO[(p, d)]['g'] == g for p, d, g in zip(HD.problem, HD.D, HD.g)]]
OURS, PBOK, SIMK = 'ours_v3_knownS', 'pbo_v3_knownS', 'sim_design_composite_v3_knownS'
PREF = ['pbo_v3_knownS', 'pbo_v3', 'pbo_v2_beta1']
ARMS = [OURS, SIMK, PBOK, 'ours_v3', 'sim_design_composite_v3', 'pbo_v3', 'ours_v2_beta1', 'pbo_v2_beta1', 'bope', 'bope_then_pick',
        'residual_two_phase_lin', 'residual_two_phase_trueg', 'ours_v3_sparse', 'sim_design_composite_v3_sparse', 'pbo_v3_sparse']
se = lambda v: np.std(v, ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan
def wx(v, alt='greater'):
    v = np.asarray(v, float)
    if np.all(v == 0): return 1.0
    return wilcoxon(v, alternative=alt, method='exact').pvalue
def holm(ps):
    ps = np.asarray(ps); o = np.argsort(ps); adj = np.empty_like(ps); run = 0
    for r, i in enumerate(o): run = max(run, min(1, ps[i] * (len(ps) - r))); adj[i] = run
    return adj
def reg(p, d, m, n=100, col='regret'):
    x = HD[(HD.problem == p) & (HD.D == d) & (HD.method == m) & (HD.n == n)].set_index('seed')[col].sort_index()
    return x
def seeds_ok(x): return list(x.index) == list(range(10))
DIMS = {p: sorted(d for (q, d) in HO if q == p) for p in set(q for q, _ in HO)}
pr = lambda *a: print(*a, flush=True)
fmt = lambda v: f'{np.mean(v):+.2f} ± {se(v):.2f}'

pr('=' * 100); pr('1. COMPLETENESS / INTEGRITY  (see a1_extract.out for the raw checks)')
comp = json.load(open(f'{OUT}/a1_completeness.json'))
pr(f"task lines {comp['task_lines']}, logs {comp['logs']}, missing {len(comp['missing'])}, multiple {len(comp['multiple'])}, stray {len(comp['stray'])}, negative rescored regrets {len(comp['negatives'])}")
V = M[M.dir.str.startswith('v5_')]
pr('code versions by directory:'); pr(V.groupby(['dir', 'code']).size().to_string())
pr(f"max |u_opt(log) - u_opt(K1)| in s: {V.du_opt_s.abs().max():.3g};  max |U(x_opt) - u_opt| in s: {V.U_xopt_minus_uref_s.abs().max():.3g}")
d = R[R.dir.str.startswith('v5_')]; diff = (d.regret - d.regret_logged).abs()
pr(f"rescored vs logged regret: max abs diff {diff.max():.3g} s (by dir: {d.assign(df=diff).groupby('dir').df.max().round(6).to_dict()})")
pr(f"budget != 100: {(V.budget != 100).sum()}; checkpoints != 10: {(V.n_ckpt != 10).sum()}; fit_failures > 0: {(V.fit_failures > 0).sum()}")
pr(f"min rescored regret anywhere (v5 dirs): {d.regret.min():.4f} s at {d.loc[d.regret.idxmin(), ['problem','D','method','seed','n']].to_dict()}")
pr('seed sets per (cell, method): all 0-9?', all(sorted(g.seed.unique()) == list(range(10)) for _, g in V.groupby(['problem', 'g', 'lam', 'lift_d', 'method'])))
lim = V.groupby(['method']).apply(lambda g: 100 * g.fits_limit.sum() / max((g.fits_limit + g.fits_ok).sum(), 1)).round(1)
pr('share of hyperparameter fits stopped at the iteration limit (%), all cells:'); pr(lim.to_string())

pr('\n' + '=' * 100); pr('2. PRIMARY TEST (notes/26 0.5, D = regret(pbo_v3_knownS) - regret(ours_v3_knownS) at 100 comparisons, d = 50)')
D50 = {}
for p in PROBS:
    a, b = reg(p, 50, PBOK), reg(p, 50, OURS); assert seeds_ok(a) and seeds_ok(b); D50[p] = (a - b).values
pooled = np.mean([D50[p] for p in PROBS], axis=0)
p_pool = wx(pooled)
pr(f'T1 pooled: per-seed mean over 5 problems: [{" ".join("%+.2f" % x for x in pooled)}]')
pr(f'  mean {pooled.mean():+.2f} ± {se(pooled):.2f} s, {np.sum(pooled > 0)}/10 seeds > 0, exact one-sided Wilcoxon p = {p_pool:.4f}')
pp = [wx(D50[p]) for p in PROBS]; ph = holm(pp)
for p, a, h in zip(PROBS, pp, ph):
    pr(f'  T1 {p}: D(50) {fmt(D50[p])} (median {np.median(D50[p]):+.2f}; {np.sum(D50[p] > 0)}/10), p = {a:.4f}, Holm {h:.4f}')
npos = sum(np.mean(D50[p]) > 0 for p in PROBS)
ref = [p_pool > 0.05, pooled.mean() < 1, npos < 2 / 3 * 5]
pr(f'  Refutation criteria: pooled p > 0.05: {ref[0]}; pooled mean D(50) < 1 s: {ref[1]}; fewer than 2/3 problems with mean D(50) > 0 ({npos}/5 positive): {ref[2]}')
pr(f'  => P2/T1 {"REFUTED" if any(ref) else "NOT REFUTED"};  "positive on every problem": {npos == 5}')
# leave-one-problem-out
for q in PROBS:
    v = np.mean([D50[p] for p in PROBS if p != q], axis=0); pr(f'    leave out {q}: pooled {v.mean():+.2f} ± {se(v):.2f}, p = {wx(v):.4f}')
# T2
pr('T2 (widening): per problem and seed, LS slope of D on log d over the included cells')
SL = {}
for p in PROBS:
    ds = DIMS[p]; Dm = np.array([(reg(p, d, PBOK) - reg(p, d, OURS)).values for d in ds])  # (n_d, 10)
    x = np.log(ds); SL[p] = np.array([np.polyfit(x, Dm[:, s], 1)[0] for s in range(10)])
sp = [wx(SL[p]) for p in PROBS]; sh = holm(sp)
for p, a, h in zip(PROBS, sp, sh):
    pr(f'  {p} d = {DIMS[p]}: slope {fmt(SL[p])} s per unit log d ({np.sum(SL[p] > 0)}/10), p = {a:.4f}, Holm {h:.4f}')
spool = np.mean([SL[p] for p in PROBS], axis=0); p_t2 = wx(spool)
pr(f'  T2 pooled slope {spool.mean():+.2f} ± {se(spool):.2f} ({np.sum(spool > 0)}/10), p = {p_t2:.4f} => widening {"REFUTED" if p_t2 > 0.05 else "NOT REFUTED"}')
pr('Sensitivity (pre-declared): cells with cube-centre regret >= 3 s only -> drops RE33 native, which is not in T1/T2: primary unchanged.')

# addendum 1: best preference-only arm
pr('\nAddendum item 1: D against the BEST preference-only arm per cell (lowest mean regret at 100 among ' + ', '.join(PREF) + ')')
BEST = {}
for (p, d) in sorted(HO):
    means = {m: reg(p, d, m).mean() for m in PREF}; BEST[(p, d)] = min(means, key=means.get)
Db = {p: (reg(p, 50, BEST[(p, 50)]) - reg(p, 50, OURS)).values for p in PROBS}
pb = np.mean([Db[p] for p in PROBS], axis=0)
pr(f'  pooled D_best(50) {pb.mean():+.2f} ± {se(pb):.2f} ({np.sum(pb > 0)}/10), p = {wx(pb):.4f};  per problem: ' + '; '.join(f'{p} [{BEST[(p,50)]}] {fmt(Db[p])} ({np.sum(Db[p]>0)}/10, p={wx(Db[p]):.3f})' for p in PROBS))
SLb = {}
for p in PROBS:
    ds = DIMS[p]; Dm = np.array([(reg(p, d, BEST[(p, d)]) - reg(p, d, OURS)).values for d in ds]); SLb[p] = np.array([np.polyfit(np.log(ds), Dm[:, s], 1)[0] for s in range(10)])
sb = np.mean([SLb[p] for p in PROBS], axis=0)
pr(f'  T2 with the best preference-only arm: pooled slope {sb.mean():+.2f} ± {se(sb):.2f}, p = {wx(sb):.4f}')

pr('\n' + '=' * 100); pr('3. PREDICTIONS')
cells = sorted(HO)
# P1 (section 9 + 0.5): g.h part of ours within 1 s of BOPE's g.h part in every included cell (means); refuted if gap > 1 s in > 1/4 of cells
rows = []
for (p, d) in cells:
    og, bg = reg(p, d, OURS, col='gh').mean(), reg(p, d, 'bope', col='gh').mean(); rows.append((p, d, og, bg, og - bg))
P1 = pd.DataFrame(rows, columns=['problem', 'd', 'ours_gh', 'bope_gh', 'gap'])
nfail_abs = int((P1.gap.abs() > 1).sum()); nfail_one = int((P1.gap > 1).sum())
pr('P1 g∘h part ours vs BOPE (means):'); pr(P1.round(2).to_string(index=False))
pr(f'  cells with |gap| > 1 s: {nfail_abs}/23; with ours worse by > 1 s: {nfail_one}/23; refuted if > 23/4 = 5.75 -> {"REFUTED" if nfail_abs > 5.75 else "NOT REFUTED"} (literal |gap|), {"REFUTED" if nfail_one > 5.75 else "NOT REFUTED"} (one-sided)')
# P2 done above. P3/section 9: ours vs sim_design_knownS at d >= 20
def pooled_seed(m1, m2, dmin=20, n=100, cells_=None):
    cs = [(p, d) for (p, d) in cells if d >= dmin] if cells_ is None else cells_
    return np.mean([(reg(p, d, m1, n) - reg(p, d, m2, n)).values for p, d in cs], axis=0), cs
v, cs = pooled_seed(SIMK, OURS)
pr(f'P3 / sec.9: sim_design_knownS − ours_knownS pooled over the {len(cs)} cells with d >= 20 (per-seed means): {fmt(v)} ({np.sum(v>0)}/10)')
pr(f'  0.5 P3 "outcome duels matter" (one-sided p that pooled ours−sim < 0): p = {wx(v):.4f} -> {"REFUTED" if wx(v) > 0.05 else "NOT REFUTED"}')
pr(f'  sec.9 prediction "ours_v3_knownS NOT better than sim_design_knownS (|difference| < 0.5 s pooled at d >= 20)": |{v.mean():.2f}| < 0.5 -> {"MATCHED" if abs(v.mean()) < 0.5 else "NOT MATCHED"}; two-sided p = {wilcoxon(v, method="exact").pvalue:.4f}')
# P4 bope_then_pick
v4, _ = pooled_seed('bope_then_pick', OURS)
pr(f'P4: bope_then_pick − ours pooled d >= 20: {fmt(v4)} ({np.sum(v4>0)}/10), one-sided p (ours better) = {wx(v4):.4f} -> {"REFUTED" if wx(v4) > 0.05 else "NOT REFUTED"}')
pr('  per cell d >= 20 (mean btp − ours): ' + '; '.join(f'{p}/{d} {(reg(p,d,"bope_then_pick")-reg(p,d,OURS)).mean():+.2f}' for p, d in cells if d >= 20))
nb = sum((reg(p, d, 'bope_then_pick') - reg(p, d, OURS)).mean() < 0 for p, d in cells if d >= 20)
pr(f'  cells d >= 20 where bope_then_pick has the lower mean: {nb}/{sum(1 for p,d in cells if d>=20)}')
# P5: native: ours not better than pbo, maybe worse by up to 0.5; at 20-40 comparisons ours worse than pbo at every d
nat = [(p, d) for (p, d) in cells if HO[(p, d)]['lift_d'] is None]
for a, b in ((PBOK, OURS), ('pbo_v3', 'ours_v3')):
    dd = [(p, (reg(p, d, a) - reg(p, d, b)).mean()) for p, d in nat]
    pr(f'P5 native ({a} − {b}) at 100: ' + ', '.join(f'{p} {x:+.2f}' for p, x in dd))
    for n in (20, 40):
        w = [(p, d, (reg(p, d, a, n) - reg(p, d, b, n)).mean()) for p, d in cells]
        k = sum(x > 0 for *_, x in w)
        pr(f'  at {n} comparisons: {b} worse than {a} (mean) in {len(w)-k}/{len(w)} cells; better in {k}  [' + ' '.join(f'{p}/{d}:{x:+.1f}' for p, d, x in w) + ']')

pr('\n' + '=' * 100); pr('4. PER CELL (regret in s at 20/40/60/100: mean ± SE, median)')
tab = []
for (p, d) in cells:
    for m in ARMS:
        for n in (20, 40, 60, 100):
            x = reg(p, d, m, n)
            if len(x) == 0: continue
            g = reg(p, d, m, n, 'gh'); a = reg(p, d, m, n, 'a')
            tab.append(dict(problem=p, d=d, method=m, n=n, seeds=len(x), mean=x.mean(), se=se(x.values), median=x.median(), gh=g.mean(), a=a.mean(), min=x.min(), max=x.max()))
TAB = pd.DataFrame(tab); TAB.to_csv(f'{OUT}/cell_regret.csv', index=False)
cnt = M[M.dir.str.startswith('v5_heldout')].groupby(['problem', 'D', 'method'])[['N_S', 'N_O', 'N_D', 'stage2_O', 'wall']].mean()
pair = []
COMP = [(PBOK, 'D vs pbo_v3_knownS'), ('BEST', 'D vs best pref-only'), (SIMK, 'sim_design_knownS'), ('ours_v3', 'ours_v3 (plain)'), ('sim_design_composite_v3', 'sim_design_v3'),
        ('ours_v2_beta1', 'ours_v2_beta1'), ('bope', 'bope'), ('bope_then_pick', 'bope_then_pick'), ('residual_two_phase_lin', 'residual_lin'), ('residual_two_phase_trueg', 'residual_trueg'),
        ('ours_v3_sparse', 'ours_v3_sparse')]
for (p, d) in cells:
    st = ST[ST.cell == HO[(p, d)]['short']].iloc[0]
    pr(f'\n--- {p} d = {d} (g = {HO[(p,d)]["g"]}, λ = {HO[(p,d)]["lam"]}; centre {st.centre_s:.1f} s, corner {st.corner_s:.1f} s, nominal BOPE floor {st.cost_s:.1f} s, min cost over near-maximisers {st.cost_min_s:.2f} s; '
       f'unimodal {st.unimodal} (share {st.share_within_0p5s:.2f}), separable {st.separable} ({st.separable_regret_s:.3f} s))')
    sub = TAB[(TAB.problem == p) & (TAB.d == d)]
    for m in ARMS:
        s = sub[sub.method == m].set_index('n')
        if len(s) == 0: continue
        c = cnt.loc[(p, d, m)] if (p, d, m) in cnt.index else None
        pr(f'  {m:31s} ' + ' | '.join(f'{s.loc[n,"mean"]:6.2f}±{s.loc[n,"se"]:4.2f} ({s.loc[n,"median"]:5.2f})' for n in (20, 40, 60, 100))
           + f' | @100 = g∘h {s.loc[100,"gh"]:+.2f} + a {s.loc[100,"a"]:+.2f}' + (f' | N_S {c.N_S:.0f} N_O {c.N_O:.1f} (stage-2 O {c.stage2_O:.1f})' if c is not None else ''))
    for m2, lab in COMP:
        mm = BEST[(p, d)] if m2 == 'BEST' else m2
        dd = (reg(p, d, mm) - reg(p, d, OURS)).values
        pair.append(dict(problem=p, d=d, comparison=lab, arm=mm, mean=dd.mean(), se=se(dd), wins=int(np.sum(dd > 0)), p_ours_better=wx(dd), p_ours_worse=wx(dd, 'less')))
        pr(f'    {lab:22s} ({mm}) − ours: {dd.mean():+6.2f} ± {se(dd):4.2f}  ours better in {np.sum(dd>0)}/10  (one-sided p ours better {wx(dd):.3f}, ours worse {wx(dd, "less"):.3f})')
PAIR = pd.DataFrame(pair); PAIR.to_csv(f'{OUT}/cell_paired.csv', index=False)

pr('\n' + '=' * 100); pr('5. HEADLINE SHAPE: slope of regret on log d per problem (per-seed LS slope, mean ± SE over seeds), s per unit log d')
shape = []
for p in PROBS:
    ds = DIMS[p]
    for m in [OURS, SIMK, PBOK, 'pbo_v3', 'pbo_v2_beta1', 'ours_v3', 'bope', 'residual_two_phase_lin', 'residual_two_phase_trueg']:
        Y = np.array([reg(p, d, m).values for d in ds]); sl = np.array([np.polyfit(np.log(ds), Y[:, s], 1)[0] for s in range(10)])
        shape.append(dict(problem=p, method=m, slope=sl.mean(), se=se(sl), first=Y[0].mean(), last=Y[-1].mean(), p_pos=wx(sl), p_neg=wx(sl, 'less')))
    bm = np.array([reg(p, d, BEST[(p, d)]).values for d in ds]); sl = np.array([np.polyfit(np.log(ds), bm[:, s], 1)[0] for s in range(10)])
    shape.append(dict(problem=p, method='BEST_pref_only', slope=sl.mean(), se=se(sl), first=bm[0].mean(), last=bm[-1].mean(), p_pos=wx(sl), p_neg=wx(sl, 'less')))
SH = pd.DataFrame(shape); SH.to_csv(f'{OUT}/shape_slopes.csv', index=False); pr(SH.round(3).to_string(index=False))
pr('Flatness criterion (exploratory, stated here): ours flat := |slope| < 2 SE or |slope| <= 0.25 s per unit log d (<= ~0.7 s over native→50); preference-only rises := best pref-only arm slope > 0 at >= 2 SE.')
for p in PROBS:
    o = SH[(SH.problem == p) & (SH.method == OURS)].iloc[0]; b = SH[(SH.problem == p) & (SH.method == 'BEST_pref_only')].iloc[0]; k = SH[(SH.problem == p) & (SH.method == PBOK)].iloc[0]
    flat = abs(o.slope) < 2 * o.se or abs(o.slope) <= 0.25; rise = b.slope > 2 * b.se; risek = k.slope > 2 * k.se
    pr(f'  {p}: ours {o.slope:+.2f} ± {o.se:.2f} -> flat {flat};  best pref-only {b.slope:+.2f} ± {b.se:.2f} -> rises {rise};  pbo_v3_knownS {k.slope:+.2f} ± {k.se:.2f} -> rises {risek};  BOTH (vs best) {flat and rise}')
