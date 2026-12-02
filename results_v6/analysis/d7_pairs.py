"""Round-1 log reading: how much do the design duels vary the a-coordinates (S = 0,1,2) and how decisive are they?"""
import json, glob, numpy as np, sys
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev_r1')
import torch
from pmpbo.task import Task, TaskConfig
R = '/pscratch/sd/i/istewart/prefbo_runs/v6_dev_r1/'
t = None
for arm in ('ours_v4', 'sim_design_composite_v4', 'ours_v4B', 'pbo_v4'):
    rows = []
    for f in sorted(glob.glob(R + f'*__{arm}__b100__s*.json')):
        j = json.load(open(f))
        if t is None: t = Task(TaskConfig(**j['task']))
        s = j['noise_scale_s']; n = 0
        for q in j['queries']:
            if q['type'] == 'S': continue
            n += 1
            if q['type'] != 'D': continue
            x1, x2 = torch.tensor([q['x1']]).double(), torch.tensor([q['x2']]).double()
            with torch.no_grad():
                da = float(t.a(x1) - t.a(x2)) / s; dg = float(t.g(t.h(x1)) - t.g(t.h(x2))) / s
            rows.append((n, q['how'] == 'screen', np.abs(np.array(q['x1'][:3]) - np.array(q['x2'][:3])).mean(), np.abs(np.array(q['x1'][3:]) - np.array(q['x2'][3:])).mean(), abs(da), abs(dg)))
    r = np.array(rows, float)
    for lo, hi in ((1, 20), (21, 50), (51, 100)):
        m = (r[:, 0] >= lo) & (r[:, 0] <= hi) & (r[:, 1] == 0)
        ms = (r[:, 0] >= lo) & (r[:, 0] <= hi) & (r[:, 1] == 1)
        print(f"{arm:26s} comparisons {lo:3d}-{hi:3d}: ordinary D duels {m.sum():4d}: mean |dx_S| {r[m, 2].mean():.3f}, |dx_rest| {r[m, 3].mean():.3f}, |da|/s {np.median(r[m, 4]):.2f}, |dgh|/s {np.median(r[m, 5]):.2f}"
              + (f" | screening {ms.sum()}: |dx_S| {r[ms, 2].mean():.3f} |da|/s {np.median(r[ms, 4]):.2f} |dgh|/s {np.median(r[ms, 5]):.2f}" if ms.any() else ''))
