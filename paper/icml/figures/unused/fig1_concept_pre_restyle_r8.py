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
n = 241
a1, a2 = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n))
Xg = np.tile(x_U, (n * n, 1))
Xg[:, i], Xg[:, j] = a1.ravel(), a2.ravel()
with torch.no_grad():
    A = task.a(torch.tensor(Xg)).numpy().reshape(n, n) / s
    GH = gh(torch.tensor(Xg)).numpy().reshape(n, n) / s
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

# ---------------------------------------------------------------- draw
# Built at the exact printed size (figure* at \textwidth = 6.75 in, included at 100 %): every text element >= 7 pt.
# No figure legend (symbols are explained in the caption); one short label per panel.
style.apply_icml()
fig, axs = plt.subplots(1, 2, figsize=(style.FULL_W, 1.72), gridspec_kw=dict(wspace=0.38))
cm_g = LinearSegmentedColormap.from_list('g', ['#fbfbfb', '#d9d9d9', '#8c8c8c', '#3b3b3b'])
cm_a = LinearSegmentedColormap.from_list('a', ['#fbf7f1', '#f2dcc0', '#d9a46a', '#8a5a1e'])
# simulator-only target / true optimum markers (same in both panels)
MK_GH = dict(marker='D', s=34, color=style.M['bope'][1], edgecolor='black', linewidth=0.6, zorder=6, clip_on=False)
MK_U = dict(marker='*', s=120, color=style.OURS, edgecolor='white', linewidth=0.6, zorder=7, clip_on=False)

ax = axs[0]
im = ax.imshow(G, extent=[lo[0], hi[0], lo[1], hi[1]], origin='lower', cmap=cm_g, aspect='auto',
               vmin=np.percentile(G, 2), vmax=G.max())
xc, yc = 0.5 * (ex[1:] + ex[:-1]), 0.5 * (ey[1:] + ey[:-1])
ax.contourf(xc, yc, mask.T, levels=[0.5, 1.5], colors=['#56B4E9'], alpha=0.22, zorder=2)
ax.contour(xc, yc, mask.T, levels=[0.5], colors=[style.OURS], linewidths=1.3, zorder=3)
ax.scatter(QS[:, 0], QS[:, 1], s=5, color='#333333', lw=0, zorder=4)
for y1, y2 in QO:
    ax.plot([y1[0], y2[0]], [y1[1], y2[1]], color='black', lw=0.6, marker='x', ms=3, mew=0.8, zorder=5)
ax.scatter(*y_gh, **MK_GH)
ax.scatter(*y_U, **MK_U)
ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1])
ax.set_xlabel(r'measured outcome $y_1$')
ax.set_ylabel(r'measured outcome $y_2$')
ax.set_title(r'(a) Outcome space: measured trade-off $g$', loc='left')
ax.grid(False)
cb = fig.colorbar(im, ax=ax, fraction=0.05, pad=0.03)
cb.set_label(r'$g(y)$ [noise scales $s$]'); cb.outline.set_linewidth(0.4)
ax.text(0.03, 0.04, r'achievable $h(\mathcal{X})$', transform=ax.transAxes, color=style.OURS, fontsize=7)

ax = axs[1]
im2 = ax.imshow(A, extent=[0, 1, 0, 1], origin='lower', cmap=cm_a, aspect='auto', vmin=A.min(), vmax=0)
ax.contour(a1, a2, GH, levels=8, colors='#4d4d4d', linewidths=0.5, linestyles='-', zorder=3)
XD = np.array([x for pair in QD for x in pair])
order = np.repeat(np.arange(len(QD)), 2)
ax.scatter(XD[:, i], XD[:, j], c=order, cmap=LinearSegmentedColormap.from_list('q', ['#c8c8c8', '#1a1a1a']), s=5, lw=0,
           zorder=4)
ax.scatter(x_gh[i], x_gh[j], **MK_GH)
ax.scatter(x_U[i], x_U[j], **MK_U)
ax.annotate('', xy=(x_U[i], x_U[j]), xytext=(x_gh[i], x_gh[j]),
            arrowprops=dict(arrowstyle='->', color='black', lw=0.7, shrinkA=4, shrinkB=6), zorder=5)
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.set_xlabel(f'design variable $x_{i + 1}$')
ax.set_ylabel(f'design variable $x_{j + 1}$')
ax.set_title(r'(b) Design space: unmeasured part $\lambda a$', loc='left')
ax.grid(False)
cb2 = fig.colorbar(im2, ax=ax, fraction=0.05, pad=0.03)
cb2.set_label(r'$\lambda a(x)$ [noise scales $s$]'); cb2.outline.set_linewidth(0.4)
mid = (0.5 * (x_gh[i] + x_U[i]), 0.5 * (x_gh[j] + x_U[j]))
ax.annotate(f'regret of diamond $= {regret_xgh:.1f}\\,s$', xy=mid, xytext=(0.36, 0.1), fontsize=7,
            ha='center', va='center', color='black', bbox=dict(fc='white', ec='none', alpha=0.75, pad=1))
style.save(fig, OUT, width=style.FULL_W)
print('saved', OUT, f'| task {spec["short"]}, lambda = {spec["lam"]}, s = {s:.5f}, regret of argmax g∘h = {regret_xgh:.2f} s')
