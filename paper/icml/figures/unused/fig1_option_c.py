"""Fig. 1, option C (single panel, column width): schematic of U(x) = g(h(x)) + a(x) and of what each query type reveals.
No data. Drawn in inch coordinates at the printed size (3.25 in wide), DejaVu Sans, 7-8 pt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

import style  # noqa: E402

OUT = os.environ.get('FIG1C_OUT', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fig1_optC'))
style.apply_icml()
matplotlib.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans'})

W, H = style.COL_W, 1.80
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

C_S, C_O, C_D = '#0072B2', '#009E73', '#D55E00'  # simulation, outcome comparison, design comparison
Y1, Y2 = 1.02, 0.50  # rows: measured path, unmeasured path
FS = 8


def box(x, y, text, w, h=0.27, fc='white', ec='#333333', fs=FS):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.05', fc=fc, ec=ec, lw=0.8))
    ax.text(x, y, text, ha='center', va='center', fontsize=fs)


def arrow(x0, y0, x1, y1):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='#333333',
                mutation_scale=7, shrinkA=0, shrinkB=0))


def bracket(x0, x1, y, text, color, up=True):
    d = 0.06 if up else -0.06
    ax.plot([x0, x0, x1, x1], [y - d, y, y, y - d], color=color, lw=1.0, solid_capstyle='butt')
    ax.text(0.5 * (x0 + x1), y + (0.04 if up else -0.04), text, ha='center', va='bottom' if up else 'top', fontsize=7,
            color=color)


# nodes: a symbol in a box, its name in words below it (7 pt)
B = 0.30  # box size
XX, XH, XY, XG, XP, XU = 0.30, 0.88, 1.44, 2.00, 2.50, 2.90
YM = 0.5 * (Y1 + Y2)


def node(x, y, sym, name, fc='white', w=B):
    box(x, y, sym, w, h=B, fc=fc)
    ax.text(x, y - B / 2 - 0.035, name, ha='center', va='top', fontsize=7, color='#333333')


node(XX, YM, '$x$', 'design')
node(XH, Y1, '$h$', 'simulator')
node(XY, Y1, '$y$', 'outcomes')
node(XG, Y1, '$g$', 'trade-off')
node(XY, Y2, '$a$', 'unmeasured')
node(XU, YM, '$U$', 'utility', fc='#f2f2f2')
ax.text(XP, YM, '+', ha='center', va='center', fontsize=10)
# edges
r = B / 2
arrow(XX + r, YM + 0.06, XH - r, Y1 - 0.02)
arrow(XX + r, YM - 0.06, XY - r, Y2 + 0.02)
arrow(XH + r, Y1, XY - r, Y1)
arrow(XY + r, Y1, XG - r, Y1)
arrow(XG + r, Y1 - 0.04, XP - 0.06, YM + 0.06)
arrow(XY + r, Y2, XP - 0.06, YM - 0.06)
arrow(XP + 0.07, YM, XU - r, YM)
# what each query reveals: brackets over the part of the model it informs
bracket(XX - r, XY + r, Y1 + 0.27, 'simulation', C_S)
bracket(XY - r, XG + r, Y1 + 0.52, 'outcome comparison', C_O)
bracket(XX - r, XU + r, Y2 - 0.33, 'design comparison', C_D, up=False)

fig.savefig(OUT + '.pdf', bbox_inches=None)
fig.savefig(OUT + '.png', dpi=300, bbox_inches=None)
print(f'[save] {OUT}: {W} x {H} in (fixed)')
