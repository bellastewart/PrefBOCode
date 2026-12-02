"""Fig. 1 (r12, notes/76): a single panel that follows BOPE's Figure 1 element by element, for one real task (RE37,
Chebyshev g, bump a on coordinates 0-2, lambda from suite/frozen_breadth.json) and one logged run of PM-PBO-SD told the
relevant variables (seed 0). Frozen code snapshot v5_R3 (read-only).

Outcome space (y1, y2): g as a filled-contour heatmap (Reds, 100 levels, smooth exponential fade to white), the
reachable outcome set h([0,1]^4) as a thick blue outline (dense Sobol sample), the outcomes the run simulated at
iterations 1, 5 and 9 (iteration k = its k-th simulation after the 10 initial Sobol designs, as logged), dashed
outlines of the reachable set estimated by the run's outcome model after those iterations (refitted from the logged
simulations with the frozen code; the run does not log intermediate models), and the outcomes of argmax U (star) and
argmax g o h (diamond). Values of g in noise scales s.
"""
import json
import os
import sys

import numpy as np

SNAP = '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3'
sys.path.insert(0, SNAP)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import torch  # noqa: E402
torch.set_num_threads(1)
from scipy.optimize import minimize  # noqa: E402
from scipy.spatial import ConvexHull  # noqa: E402,F401
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from pmpbo.task import Task, TaskConfig  # noqa: E402
from pmpbo.problems import sobol  # noqa: E402
import style  # noqa: E402

OUT = os.environ.get('FIG1_OUT', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fig1_concept'))
FROZEN = '/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'
LOGDIR = '/pscratch/sd/i/istewart/prefbo_runs/suite_breadth'

spec = [t for t in json.load(open(FROZEN))['tasks'] if t['problem'] == 'RE37' and t['g'] == 'chebyshev' and t['a'] == 'bump'][0]
cfg = TaskConfig(problem='RE37', g='chebyshev', a='bump', a_coords=tuple(spec['a_coords']), lam=spec['lam'])
task = Task(cfg)
s = task.s
assert abs(s - spec['s']) < 1e-12, (s, spec['s'])
assert cfg.short() == spec['short'], (cfg.short(), spec['short'])

# true optimum: the cached x_opt / u_opt in the logs of this task (scoring.py: Sobol + L-BFGS-B multistart)
log = json.load(open(os.path.join(LOGDIR, spec['short'] + '__oracle__b100__s0.json')))
x_U = np.array(log['x_opt'])
u_opt = log['u_opt']
assert abs(u_opt - spec['u_opt']) < 1e-12


def f_np(fun):
    def f(x):
        X = torch.tensor(np.clip(x, 0, 1)).unsqueeze(0)
        with torch.no_grad():
            return -fun(X).item()
    return f


gh = lambda X: task.g(task.h(X))  # noqa: E731
U = task.U
# argmax of g∘h (the measured part only): Sobol screen + L-BFGS-B polish
Xs = sobol(2 ** 14, task.D, 7)
with torch.no_grad():
    v = gh(Xs)
starts = Xs[v.argsort(descending=True)[:24]].numpy()
best = min((minimize(f_np(gh), x0, method='L-BFGS-B', bounds=[(0, 1)] * task.D) for x0 in starts), key=lambda r: r.fun)
x_gh = np.clip(best.x, 0, 1)
with torch.no_grad():
    U_at = lambda x: U(torch.tensor(x).unsqueeze(0)).item()  # noqa: E731
    regret_xgh = (u_opt - U_at(x_gh)) / s
    assert U_at(x_U) >= U_at(x_gh)
print('x*_U', np.round(x_U, 3), ' x*_gh', np.round(x_gh, 3), f' regret of argmax g∘h = {regret_xgh:.2f} s',
      f'(log refs bope_floor {log["refs"]["bope_floor"] / s:.2f} s)')

# ---------------------------------------------------------------- outcome-space data
XLIM, YLIM = (-0.15, 1.15), (-0.2, 1.15)
Xd = sobol(2 ** 16, task.D, 11)
with torch.no_grad():
    Yd = task.h(Xd).numpy()
    y_U = task.h(torch.tensor(x_U).unsqueeze(0)).numpy()[0]
    y_gh = task.h(torch.tensor(x_gh).unsqueeze(0)).numpy()[0]
g1, g2 = np.meshgrid(np.linspace(*XLIM, 400), np.linspace(*YLIM, 400))  # covers the axes limits exactly
with torch.no_grad():
    G = task.g(torch.tensor(np.stack([g1, g2], -1))).numpy() / s
from scipy.ndimage import binary_closing, binary_fill_holes, gaussian_filter  # noqa: E402
NB = 160
ex = np.linspace(XLIM[0], XLIM[1], NB + 1); ey = np.linspace(YLIM[0], YLIM[1], NB + 1)
xc, yc = 0.5 * (ex[1:] + ex[:-1]), 0.5 * (ey[1:] + ey[:-1])


def outline_mask(Y):
    """Smoothed occupancy mask of an outcome cloud on the NB x NB grid; its 0.5 level is the set's outline."""
    Hh, _, _ = np.histogram2d(Y[:, 0], Y[:, 1], bins=NB, range=[XLIM, YLIM])
    return gaussian_filter(binary_fill_holes(binary_closing(Hh > 0, iterations=2)).astype(float), 1.0).T


mask = outline_mask(Yd)

# ---------------------------------------------------------------- queries of one logged run of ours (seed 0)
# r8 (notes/66): the dots now come from PM-PBO-SD (sim_design_composite_v3_knownS, frozen code v5_R3, hash
# e450d3c649c72ddc; RE37 is the development problem). Before r8 they came from the earlier version ours_v2_beta1.
RUN = os.environ.get('FIG1_RUN', os.path.join('/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev',
                     spec['short'] + '__sim_design_composite_v3_knownS__b100__s0.json'))
jr = json.load(open(RUN))
QS = np.array([q['y'] for q in jr['queries'] if q['type'] == 'S'])
QO = [(q['y1'], q['y2']) for q in jr['queries'] if q['type'] == 'O']
QD = [(q['x1'], q['x2']) for q in jr['queries'] if q['type'] == 'D']
run_regret = jr['final']['regret'] / jr['noise_scale_s']
print(f'run {os.path.basename(RUN)}: {len(QS)} simulations, {len(QO)} outcome and {len(QD)} design comparisons, final regret {run_regret:.2f} s')

# ---------------------------------------------------------------- iterations shown (as BOPE: 1, 5, 9)
# Iteration k = the run's k-th simulation after its 10 initial Sobol designs (one simulation every second human
# comparison). Rule fixed as in BOPE's figure (iterations 1, 5, 9), not chosen by position.
ITERS = (1, 5, 9)
SQ = [q for q in jr['queries'] if q['type'] == 'S']
n_init = sum(q['how'] == 'sobol_init' for q in SQ)
assert n_init == 10 and all(q['how'] != 'sobol_init' for q in SQ[n_init:])
Y_it = {k: np.array(SQ[n_init + k - 1]['y']) for k in ITERS}

# dashed: the reachable set under the run's outcome model after iteration k = posterior mean of the GP fitted (frozen
# code, models.fit_outcome_model, as the run does after each simulation) to the logged simulations up to iteration k,
# evaluated on a Sobol sample of designs. Cached.
from pmpbo import models as M  # noqa: E402
cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_cache', 'fig1_hhat_' + os.path.basename(RUN).replace('.json', '') + '.npz')
Xh = sobol(2 ** 14, task.D, 23)
if os.path.exists(cache):
    YH = dict(np.load(cache))
else:
    YH = {}
    for k in ITERS:
        torch.manual_seed(0)
        Xs = torch.tensor([q['x'] for q in SQ[:n_init + k]], dtype=torch.double)
        Ys = torch.tensor([q['y'] for q in SQ[:n_init + k]], dtype=torch.double)
        hm = M.fit_outcome_model(Xs, Ys)
        with torch.no_grad():
            YH[str(k)] = M.h_mean(hm, Xh).numpy()
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    np.savez_compressed(cache, **YH)
print('iteration outcomes:', {k: np.round(v, 3).tolist() for k, v in Y_it.items()}, ' y_U', np.round(y_U, 3), ' y_gh', np.round(y_gh, 3))

# ---------------------------------------------------------------- draw (BOPE Fig. 1, element by element)
import matplotlib  # noqa: E402,F811
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402,F811
from matplotlib import patheffects as pe  # noqa: E402
style.apply_icml()
matplotlib.rcParams.update({
    'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans', 'font.size': 7.5, 'axes.labelsize': 7.5,
    'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5, 'legend.fontsize': 7.5, 'legend.title_fontsize': 7.5,
    'axes.spines.top': True, 'axes.spines.right': True, 'axes.linewidth': 0.8, 'axes.grid': False,
    'xtick.major.size': 3.5, 'ytick.major.size': 3.5, 'xtick.major.pad': 3, 'ytick.major.pad': 3, 'axes.labelpad': 3,
})
BLUE = '#1a8cff'
SHADES = ('#000000', '#808080', '#e6e6e6')
GAMMA = 1.6  # colour intensity ((g - min g) / (max g - min g))^GAMMA over the view: darkest at the best g, smooth
# fade to white at the lowest g (lower-left), no cutoff

W, H = style.COL_W, 2.72
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0.45 / W, 0.36 / H, 2.72 / W, 2.30 / H])
ax.contourf(g1, g2, ((G - G.min()) / (G.max() - G.min())) ** GAMMA, levels=np.linspace(0, 1, 101), cmap='Reds', zorder=0,
            antialiased=False, rasterized=True)  # rasterised filled contours: no seams in PDF viewers
for k, c in zip(ITERS, SHADES):
    ax.contour(xc, yc, outline_mask(YH[str(k)]), levels=[0.5], colors=[c], linewidths=1.0, linestyles='--', zorder=2)
ax.contour(xc, yc, mask, levels=[0.5], colors=[BLUE], linewidths=2.0, zorder=3)
ax.scatter(*y_gh, marker='D', s=15, color='white', edgecolor='black', linewidth=0.8, zorder=7)
ax.scatter(*y_U, marker='*', s=80, color='white', edgecolor='black', linewidth=0.8, zorder=7)
for k, c in zip(ITERS, SHADES):
    eff = [pe.withStroke(linewidth=3.2, foreground='#666666')] if k == ITERS[-1] else None
    ax.plot(*Y_it[k], marker='x', ls='none', ms=5.5, mew=2.0, color=c, path_effects=eff, zorder=6, label=str(k))
ax.set_xlim(*XLIM); ax.set_ylim(*YLIM)
ax.set_xticks([0, 0.5, 1.0]); ax.set_yticks([0, 0.5, 1.0])
ax.set_xlabel('y1 (outcome 1)')
ax.set_ylabel('y2 (outcome 2)')
leg = ax.legend(title='Iteration', loc='upper right', frameon=True, fancybox=True, framealpha=1, edgecolor='#cccccc',
                handlelength=1.2, handletextpad=0.6, borderpad=0.4, labelspacing=0.3)
fig.savefig(OUT + '.pdf', bbox_inches=None)
fig.savefig(OUT + '.png', dpi=300, bbox_inches=None)
print(f'[save] {OUT}: {W} x {H} in (fixed)')
