"""Fig. 1 (concept, full width, two panels) from one real task: RE37, Chebyshev g, interior bump a on coordinates 0-2,
lambda from suite/frozen_breadth.json. Evaluates task functions of the frozen code snapshot only (no method is run).

Left: outcome space (y1, y2) with g as a heatmap, the achievable outcome set h([0,1]^4) (dense Sobol sample, its
outline), the outcome vector of argmax g(h(x)) (what a simulator-only method aims for) and of argmax U.
Right: a 2-D slice of design space through the true optimum x*_U (the two coordinates on which the two optima differ
most; the other two held at x*_U) with lambda*a(x) as a heatmap, thin contours of g(h(x)), and both optima.
All values in noise scales s.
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

# ---------------------------------------------------------------- left panel data: outcome space
Xd = sobol(2 ** 16, task.D, 11)
with torch.no_grad():
    Yd = task.h(Xd).numpy()
    y_U = task.h(torch.tensor(x_U).unsqueeze(0)).numpy()[0]
    y_gh = task.h(torch.tensor(x_gh).unsqueeze(0)).numpy()[0]
lo = np.minimum(Yd.min(0), 0) - 0.05
hi = np.maximum(Yd.max(0), 1) + 0.05
g1, g2 = np.meshgrid(np.linspace(lo[0], hi[0], 300), np.linspace(lo[1], hi[1], 300))
with torch.no_grad():
    G = task.g(torch.tensor(np.stack([g1, g2], -1))).numpy() / s
# achievable set as an occupancy mask on a fine grid (shown as a filled region with an outline)
nb = 160
H, ex, ey = np.histogram2d(Yd[:, 0], Yd[:, 1], bins=nb, range=[[lo[0], hi[0]], [lo[1], hi[1]]])
from scipy.ndimage import binary_closing, binary_fill_holes, gaussian_filter  # noqa: E402
mask = gaussian_filter(binary_fill_holes(binary_closing(H > 0, iterations=2)).astype(float), 1.0)  # smooth outline

# ---------------------------------------------------------------- right panel data: design slice through x*_U
diff = np.abs(x_U - x_gh)
i, j = sorted(np.argsort(-diff)[:2])
n = 261
PAD = 0.05  # axes limits [-PAD, 1 + PAD] so the optima on the boundary stay inside the frame. a is the quadratic bump
# lambda * c_a * a_bump(x) (pmpbo/hidden.py), evaluated with the frozen formula on the padded grid (its smooth extension
# 0.05 beyond the box), so the heatmap fills the plotted area without an edge or a strip.
from pmpbo import hidden  # noqa: E402
a1, a2 = np.meshgrid(np.linspace(-PAD, 1 + PAD, n), np.linspace(-PAD, 1 + PAD, n))
Xg = np.tile(x_U, (n * n, 1))
Xg[:, i], Xg[:, j] = a1.ravel(), a2.ravel()
with torch.no_grad():
    A = (task.cfg.lam * task.c_a * hidden.a_bump(torch.tensor(Xg), task.cfg.a_coords)).numpy().reshape(n, n) / s
    inside = (Xg >= 0).all(1) & (Xg <= 1).all(1)
    assert np.allclose(A.ravel()[inside], task.a(torch.tensor(Xg[inside])).numpy() / s)  # same as Task.a on the box
print(f'slice coordinates x{i + 1}, x{j + 1}; others fixed at x*_U:', {k + 1: round(x_U[k], 3) for k in range(task.D) if k not in (i, j)},
      ' x*_gh other coords:', {k + 1: round(x_gh[k], 3) for k in range(task.D) if k not in (i, j)})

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

xc, yc = 0.5 * (ex[1:] + ex[:-1]), 0.5 * (ey[1:] + ey[:-1])

# ---------------------------------------------------------------- iterations shown (BOPE Fig. 1 convention, sparse)
# r10 (notes/76): BOPE shows the 1-2 points queried at three iterations. An iteration ("round") of the run is one human
# comparison; on every second round the run first simulates one design (methods/v3.py: t += 1; if t % sim_every == 0).
# Rule: the first, the middle and the last round that contain both a simulation and a comparison: rounds 2, 50, 100.
# (a) shows the one outcome simulated in that round, (b) the two designs compared in it (projected onto the slice).
ROUNDS = (2, 50, 100)
roundS, nD = [], 0
for q in jr['queries']:
    if q['type'] == 'D':
        nD += 1
    elif q['type'] == 'S':
        roundS.append(nD + 1 if q['how'] != 'sobol_init' else 0)  # a paced simulation precedes that round's comparison
roundS = np.array(roundS)
for r in ROUNDS:
    assert (roundS == r).sum() == 1, r

# ---------------------------------------------------------------- draw
# figure* at \textwidth (6.75 in) with two square panels and one single-row legend below; built at print size and
# included at 100 %: labels 8 pt, ticks and legend 7 pt. DejaVu Sans as in BOPE (Fig. 1 only; style.py unchanged).
style.apply_icml()
matplotlib.rcParams.update({
    'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans', 'axes.spines.top': True, 'axes.spines.right': True,
    'axes.linewidth': 0.5, 'axes.edgecolor': '#8c8c8c', 'xtick.color': '#555555', 'ytick.color': '#555555',
    'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black', 'legend.fontsize': 7, 'xtick.labelsize': 7,
    'ytick.labelsize': 7, 'axes.labelsize': 8, 'axes.titlesize': 8, 'axes.titlepad': 5, 'axes.labelpad': 3,
})
from matplotlib import patheffects as pe  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

BLUE = '#0a8cf0'  # BOPE's outline blue
# Soft BOPE-like heatmap: colour intensity exp((v - max) / TAU), i.e. it halves every TAU*ln2 noise scales below the
# panel's maximum and fades smoothly to white, no cutoff. 80 filled levels on a grid that covers the axes limits.
# (a) TAU = 20 s: g peaks far outside the reachable set (top-right corner), so a shorter scale leaves h(X) nearly white.
# (b) TAU = 12 s: the diamond (12.2 s below the slice maximum) shows at about one third of full intensity.
TAU_A, TAU_B = 20.0, 12.0
REDS = plt.get_cmap('Reds')


def heat(ax, X1, X2, V, tau):
    ax.contourf(X1, X2, np.exp((V - V.max()) / tau), levels=np.linspace(0, 1, 161), cmap=REDS, zorder=0,
                antialiased=False, rasterized=True)  # rasterised: no seams between bands in PDF viewers


SHADES = ('#000000', '#7f7f7f', '#d9d9d9')
EDGE = [None, None, [pe.withStroke(linewidth=2.4, foreground='#555555')]]  # thin dark edge for the light-grey cross
HALO = [pe.withStroke(linewidth=2.5, foreground='white')]  # optima are drawn last, with a thin white halo
MKX = dict(marker='x', linestyle='none', ms=5.5, mew=1.6, zorder=6)  # crosses smaller than the optima
MK_U = dict(marker='*', s=120, color='white', edgecolor='black', linewidth=0.8, zorder=9, path_effects=HALO)
MK_GH = dict(marker='D', s=48, color='white', edgecolor='black', linewidth=0.9, zorder=9, path_effects=HALO)
# Late queries coincide with the optimum (the run converges), so each panel has a zoom inset on the optimum region in
# an empty corner. Crosses inside the zoom box are drawn only in the inset; nothing is moved or jittered.
ZOOM_A = (0.615, 0.805, 0.545, 0.735)  # y1, y2 window (0.19 wide) around star, diamond and the two late outcomes
ZOOM_B = (0.62, 0.79, 0.155, 0.325)  # x2, x3 window (0.17 wide) around the star and the late design pairs
INS_A, INS_B = [0.02, 0.02, 0.33, 0.33], [0.6, 0.6, 0.38, 0.38]  # empty corners (axes fractions)
MKX_IN = {**MKX, 'ms': 5.0, 'mew': 1.5}
MK_U_IN, MK_GH_IN = {**MK_U, 's': 85}, {**MK_GH, 's': 36}

# figure* at \textwidth: fixed layout in inches, saved without a tight bbox (the PDF is exactly FULL_W x FIG_H and is
# included at 100 %), so the 8 pt labels and 7 pt ticks / legend print at that size. Panels centred, close together.
PANEL, YL, GAP = 2.4, 0.55, 0.62  # GAP = frame-to-frame, holds (b)'s tick labels and y label (empty space ~0.1 in)
X0 = (style.FULL_W - (YL + 2 * PANEL + GAP)) / 2 + YL
Y0, FIG_H = 0.66, 0.66 + 2.4 + 0.24
fig = plt.figure(figsize=(style.FULL_W, FIG_H))
axs = [fig.add_axes([x / style.FULL_W, Y0 / FIG_H, PANEL / style.FULL_W, PANEL / FIG_H]) for x in (X0, X0 + PANEL + GAP)]


def inzoom(pt, z):
    return z[0] <= pt[0] <= z[1] and z[2] <= pt[1] <= z[3]


def finish_inset(ax, ins, z):
    ins.set_xlim(z[0], z[1]); ins.set_ylim(z[2], z[3])
    ins.set_xticks([]); ins.set_yticks([])
    for sp in ins.spines.values():
        sp.set_edgecolor('#555555'); sp.set_linewidth(0.6)
    ax.indicate_inset_zoom(ins, edgecolor='#555555', linewidth=0.6, alpha=1)


ax = axs[0]
ins = ax.inset_axes(INS_A, zorder=10)
for a_ in (ax, ins):
    heat(a_, g1, g2, G, TAU_A)
    a_.contour(xc, yc, mask.T, levels=[0.5], colors=[BLUE], linewidths=1.8, zorder=3)
for r, c, e in zip(ROUNDS, SHADES, EDGE):
    y = QS[roundS == r][0]
    ins.plot(y[0], y[1], color=c, path_effects=e, **MKX_IN)
    if not inzoom(y, ZOOM_A):
        ax.plot(y[0], y[1], color=c, path_effects=e, **MKX)
for a_, mu, mg in ((ax, MK_U, MK_GH), (ins, MK_U_IN, MK_GH_IN)):
    a_.scatter(*y_gh, **mg)
    a_.scatter(*y_U, **mu)
ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1])
finish_inset(ax, ins, ZOOM_A)
ax.set_xlabel(r'outcome 1 ($y_1$)')
ax.set_ylabel(r'outcome 2 ($y_2$)')
ax.set_title(r'(a) Outcome space: trade-off $g$', loc='left')

ax = axs[1]
ins = ax.inset_axes(INS_B, zorder=10)
for a_ in (ax, ins):
    heat(a_, a1, a2, A, TAU_B)
for r, c, e in zip(ROUNDS, SHADES, EDGE):
    P = np.array(QD[r - 1])[:, [i, j]]  # the two designs compared in round r, projected onto the slice
    for x in P:
        ins.plot(x[0], x[1], color=c, path_effects=e, **MKX_IN)
        if not inzoom(x, ZOOM_B):
            ax.plot(x[0], x[1], color=c, path_effects=e, **MKX)
for a_, mu, mg in ((ax, MK_U, MK_GH), (ins, MK_U_IN, MK_GH_IN)):
    a_.scatter(x_gh[i], x_gh[j], **mg)
    a_.scatter(x_U[i], x_U[j], **mu)
ax.set_xlim(-PAD, 1 + PAD); ax.set_ylim(-PAD, 1 + PAD)
finish_inset(ax, ins, ZOOM_B)
ax.set_xlabel(f'design variable {i + 1} ($x_{i + 1}$)')
ax.set_ylabel(f'design variable {j + 1} ($x_{j + 1}$)')
ax.set_title(r'(b) Design space: unmeasured part $\lambda a$', loc='left')

for ax in axs:
    ax.set_box_aspect(1)
    ax.grid(False)
    ax.set_xticks([0, 0.5, 1]); ax.set_yticks([0, 0.5, 1])
    ax.set_xticklabels(['0', '0.5', '1']); ax.set_yticklabels(['0', '0.5', '1'])

H = [Line2D([], [], color=c, path_effects=e, **{**MKX, 'ms': 5.5}) for c, e in zip(SHADES, EDGE)]
L = [f'round {r}' for r in ROUNDS]
H += [Line2D([], [], marker='*', ms=9, mfc='white', mec='black', mew=0.8, ls='none'),
      Line2D([], [], marker='D', ms=5.5, mfc='white', mec='black', mew=0.9, ls='none'),
      Line2D([], [], color=BLUE, lw=1.8)]
L += ['true optimum', 'simulator-only optimum', r'reachable outcomes $h(\mathcal{X})$']
leg = fig.legend(H, L, loc='lower center', bbox_to_anchor=(0.5, 0.0), ncol=6, frameon=False, handlelength=1.3,
                 handletextpad=0.35, columnspacing=0.9, borderaxespad=0.1)
fig.savefig(OUT + '.pdf', bbox_inches=None)
fig.savefig(OUT + '.png', dpi=300, bbox_inches=None)
print(f'[save] {OUT}: {style.FULL_W} x {FIG_H:.2f} in (fixed, no tight bbox); panels {PANEL} in, x0 {X0:.2f} in')
print('round outcomes (a):', {r: np.round(QS[roundS == r][0], 3).tolist() for r in ROUNDS}, 'y_U', np.round(y_U, 3), 'y_gh', np.round(y_gh, 3))
