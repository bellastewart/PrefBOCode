"""Fig. 1 (chosen option B, single panel, column width; notes/76): the three parts of U = g(h(x)) + lambda*a(x) along a 1-D line through
design space that passes through both optima, for the same task as before (RE37, Chebyshev g, bump a on coordinates
0-2, lambda = 3.93; suite/frozen_breadth.json). Real task functions of the frozen code snapshot v5_R3 (no method run,
no run data).

Line: x(t) = x*_gh + t (x*_U - x*_gh), t in [0, T_MAX] (t = 0 is the maximiser of g o h, the target of a method that
sees only the simulator; t = 1 is the maximiser of U). The line leaves [0,1]^4 for t < 0 (x3 < 0), so it starts at
t = 0; T_MAX keeps all coordinates in [0, 1]. Values in noise scales s.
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
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

from pmpbo.task import Task, TaskConfig  # noqa: E402
from pmpbo.problems import sobol  # noqa: E402
import style  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('FIG1_OUT', os.path.join(os.path.dirname(HERE), 'fig1_concept'))
FROZEN = '/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'
LOGDIR = '/pscratch/sd/i/istewart/prefbo_runs/suite_breadth'

spec = [t for t in json.load(open(FROZEN))['tasks'] if t['problem'] == 'RE37' and t['g'] == 'chebyshev' and t['a'] == 'bump'][0]
cfg = TaskConfig(problem='RE37', g='chebyshev', a='bump', a_coords=tuple(spec['a_coords']), lam=spec['lam'])
task = Task(cfg)
s = task.s
assert abs(s - spec['s']) < 1e-12
log = json.load(open(os.path.join(LOGDIR, spec['short'] + '__oracle__b100__s0.json')))
x_U = np.array(log['x_opt'])
gh = lambda X: task.g(task.h(X))  # noqa: E731

# argmax of g o h: identical procedure to fig1_concept.py (Sobol screen + L-BFGS-B polish), cached
cache = os.path.join(HERE, '_cache', 'fig1_xgh.npy')
if os.path.exists(cache):
    x_gh = np.load(cache)
else:
    def f(x):
        with torch.no_grad():
            return -gh(torch.tensor(np.clip(x, 0, 1)).unsqueeze(0)).item()
    Xs = sobol(2 ** 14, task.D, 7)
    with torch.no_grad():
        v = gh(Xs)
    starts = Xs[v.argsort(descending=True)[:24]].numpy()
    best = min((minimize(f, x0, method='L-BFGS-B', bounds=[(0, 1)] * task.D) for x0 in starts), key=lambda r: r.fun)
    x_gh = np.clip(best.x, 0, 1)
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    np.save(cache, x_gh)

T_MAX = 2.0
t = np.linspace(0, T_MAX, 801)
X = x_gh[None] + t[:, None] * (x_U - x_gh)[None]
assert X.min() >= -1e-12 and X.max() <= 1 + 1e-12
with torch.no_grad():
    Xt = torch.tensor(X)
    GH = gh(Xt).numpy() / s
    A = task.a(Xt).numpy() / s
U = GH + A
i0, i1 = 0, int(np.argmin(np.abs(t - 1)))
regret = U[i1] - U[i0]
print(f'x*_U {np.round(x_U, 3)}  x*_gh {np.round(x_gh, 3)}  regret along the line {regret:.2f} s')
print(f'argmax_t gh = {t[GH.argmax()]:.3f}, argmax_t U = {t[U.argmax()]:.3f}; at t=0: gh {GH[0]:.2f} a {A[0]:.2f} U {U[0]:.2f};'
      f' at t=1: gh {GH[i1]:.2f} a {A[i1]:.2f} U {U[i1]:.2f}')

# ---------------------------------------------------------------- draw (BOPE typography, one panel, column width)
# DejaVu Sans, 9 pt axis labels, 8 pt ticks and annotations (as the BOPE-Fig.-3-style results figures). Colours are
# NOT method colours of style.M (ours #0072B2, PBO #D55E00, ...): U black, measured part grey, unmeasured part sienna.
style.apply_icml()
matplotlib.rcParams.update({
    'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans', 'axes.spines.top': False,
    'axes.spines.right': False, 'axes.linewidth': 0.6, 'axes.edgecolor': '#555555', 'xtick.labelsize': 8,
    'ytick.labelsize': 8, 'axes.labelsize': 9, 'axes.labelpad': 2,
})
FS = 8
C_G, C_A, C_U = '#6b6b6b', '#A0522D', '#000000'
W, H = style.COL_W, 2.58
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0.50 / W, 0.40 / H, 1.62 / W, 1.70 / H])
ax.plot(t, U, color=C_U, lw=1.9, zorder=4)
ax.plot(t, GH, color=C_G, lw=1.5, ls=(0, (5, 1.8)), zorder=3)
ax.plot(t, A, color=C_A, lw=1.5, ls=(0, (1.2, 1.4)), zorder=3)
# direct labels at the right ends of the curves
for v, c, lab in ((U[-1], C_U, 'utility $U$'), (GH[-1], C_G, 'measured\npart $g(h(x))$'), (A[-1], C_A, 'unmeasured\npart $\\lambda a(x)$')):
    ax.annotate(lab, xy=(T_MAX, v), xytext=(4, 0), textcoords='offset points', va='center', ha='left', color=c,
                fontsize=FS, linespacing=1.0, annotation_clip=False)
YTOP = 3.0
# the two optima: dotted guides from the marker up, markers on U, labels above the axes (clear of the top tick)
for tt, mk, ms, lab, ha, dx in ((0.0, 'D', 6, 'simulator-\nonly\noptimum', 'left', -5), (1.0, '*', 11, 'true\noptimum', 'center', 0)):
    ax.plot([tt, tt], [U[int(np.argmin(np.abs(t - tt)))], YTOP], color='#999999', lw=0.7, ls=':', zorder=1)
    ax.plot(tt, U[int(np.argmin(np.abs(t - tt)))], marker=mk, ms=ms, mfc='white', mec='black', mew=0.9, zorder=6,
            clip_on=False, ls='none')
    ax.annotate(lab, xy=(tt, 1.0), xycoords=('data', 'axes fraction'), xytext=(dx, 4), textcoords='offset points',
                ha=ha, va='bottom', fontsize=FS, linespacing=1.0, annotation_clip=False)
# regret bracket at the simulator-only optimum: from U there up to the level of the true optimum; label below the curve
ax.plot([0, 1], [U[i1], U[i1]], color='#999999', lw=0.7, ls=':', zorder=1)
xb = 0.10
ax.annotate('', xy=(xb, U[i1]), xytext=(xb, U[i0]), arrowprops=dict(arrowstyle='<->', lw=0.8, color='black',
            shrinkA=0, shrinkB=0))
ax.text(xb + 0.07, -26.4, f'regret {regret:.0f} noise scales', fontsize=FS, va='center', ha='left')
ax.set_xlim(0, T_MAX); ax.set_ylim(-27.6, YTOP)
ax.set_xticks([0, 1, 2]); ax.set_yticks([0, -10, -20])
ax.set_xlabel('position on a line through both optima')
ax.set_ylabel('utility (noise scales)')
ax.grid(False)
fig.savefig(OUT + '.pdf', bbox_inches=None)
fig.savefig(OUT + '.png', dpi=300, bbox_inches=None)
print(f'[save] {OUT}: {W} x {H} in (fixed)')
