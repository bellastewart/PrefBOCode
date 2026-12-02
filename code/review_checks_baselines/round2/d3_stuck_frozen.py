"""Read-only + hidden-function evaluation of LOGGED designs: are the stuck runs of the residual arms sitting at the proxy's optimum?
For the fixed linear proxy p(y) = mean(y): percentile of p(h(x_rec at 100)) among p(h(.)) on 2^14 Sobol designs (100 = the proxy's
optimum), and how far x_rec is from the true optimum in the coordinates a depends on; stuck against other runs. Also model state
at the last checkpoint (lengthscales relative to the cube, plausible-set size, pair distance over the last 20 duels)."""
import json, glob, os, collections, numpy as np
from common import *
from pmpbo.problems import sobol
P = "/pscratch/sd/i/istewart/prefbo_runs/"
T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']; idx = {t['short']: i for i, t in enumerate(T, 1)}
tasks = {}; ref = {}
def get(ti):
    if ti not in tasks:
        t = T[ti - 1]; tk = Task(TaskConfig(problem=t['problem'], g=t['g'], a=t['a'], a_coords=tuple(t['a_coords'] or (0, 1)), lam=t['lam']))
        with torch.no_grad(): ref[ti] = tk.h(sobol(2**14, tk.D, 99)).mean(-1).sort().values
        tasks[ti] = tk
    return tasks[ti]
rows = collections.defaultdict(list)
for d, m in (("suite_baselines", "residual_two_phase_lin"), ("suite_baselines2", "residual_two_phase_lin_sched"), ("suite_baselines2", "residual_two_phase_wlin"), ("suite_baselines2", "residual_two_phase_wlin_sched"), ("suite_baselines", "residual_two_phase_trueg"), ("suite_baselines2", "residual_two_phase_trueg_sched")):
    for p in glob.glob(P + d + f"/*__{m}__b100__s*.json"):
        L = json.load(open(p)); ti = idx[os.path.basename(p).split("__")[0]]; tk = get(ti); s = L["noise_scale_s"]; cps = L["checkpoints"]
        r = np.array([c["regret"] / s for c in cps]); x100, x60 = np.array(cps[-1]["x_rec"]), np.array(cps[5]["x_rec"])
        stuck = r[-1] >= 1 and np.abs(r[5:] - r[-1]).max() < 0.25 and np.abs(x100 - x60).max() < 0.05
        with torch.no_grad(): pv = float(tk.h(torch.tensor(x100)[None]).mean())
        pct = 100 * float((ref[ti] <= pv).double().mean())
        Dq = [q for q in L["queries"] if q["type"] == "D"][-20:]
        rr = [q for q in L["rounds"] if q["action"] == "D"][-20:]
        ac = T[ti - 1]['a_coords']; xo = np.array(L["x_opt"])
        da = float(np.abs(x100 - xo)[ac].max()) if ac else np.nan
        onb = float(np.mean((x100 < 1e-6) | (x100 > 1 - 1e-6)))
        h = cps[-1]["hyper"]["pref"]
        rows[(m, bool(stuck))].append(dict(pct=pct, da=da, onb=onb, npl=np.mean([q["n_plausible"] for q in rr]), ncand=np.mean([q["n_cand"] for q in rr]), uD=np.mean([q["u_D"] for q in rr]),
                                           dist=np.mean([np.abs(np.array(q["x1"]) - np.array(q["x2"])).max() for q in Dq]), lsmax=max(h["lengthscale"]), s2=h["outputscale"], R=r[-1],
                                           corr=cps[-1].get("diag", {}).get("corr_U", np.nan), fw=np.mean([q["label"] for q in Dq])))
print("arm | stuck? | n | median proxy percentile of x_rec (lin proxy) | share >= 99th pct | median sup-distance to x* in a-coordinates | share of coordinates on the cube boundary | plausible set (last 20) | u_D | pair sup-dist | corr_U | median R100")
for (m, st), v in sorted(rows.items()):
    f = lambda k, fn=np.nanmedian: fn([x[k] for x in v])
    print(f"{m.replace('residual_two_phase_', ''):12s} | {'stuck' if st else 'other'} | {len(v):3d} | {f('pct'):5.1f} | {np.mean([x['pct'] >= 99 for x in v]):.2f} | {f('da'):.2f} | {f('onb', np.mean):.2f} | {f('npl'):.0f}/{f('ncand'):.0f} | {f('uD'):.2f} | {f('dist'):.3f} | {f('corr'):.2f} | {f('R'):.2f}")
