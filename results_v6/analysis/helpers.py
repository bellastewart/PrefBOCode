"""Shared helper: rebuild the duel data of a logged run up to c human comparisons (outcome model refitted on the
simulations made up to that point)."""
import sys
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev')
import torch
from pmpbo.task import Task, TaskConfig
from pmpbo import models as M

def data_upto(j, c):
    t = Task(TaskConfig(**j['task'])); m, D = t.m, t.D
    Xs, Ys, O, Dq, n = [], [], [], [], 0
    for q in j['queries']:
        if q['type'] == 'S': Xs.append(q['x']); Ys.append(q['y']); continue
        if n >= c: break
        (O if q['type'] == 'O' else Dq).append(q); n += 1
    w = lambda q, a, b: (q[a], q[b]) if q['label'] == 1 else (q[b], q[a])
    Xs, Ys = torch.tensor(Xs).double(), torch.tensor(Ys).double()
    hm = M.fit_outcome_model(Xs, Ys); hmean = lambda X: M.h_mean(hm, X)
    Yw = torch.tensor([w(q, 'y1', 'y2')[0] for q in O]).double().reshape(-1, m); Yl = torch.tensor([w(q, 'y1', 'y2')[1] for q in O]).double().reshape(-1, m)
    Xw = torch.tensor([w(q, 'x1', 'x2')[0] for q in Dq]).double(); Xl = torch.tensor([w(q, 'x1', 'x2')[1] for q in Dq]).double()
    with torch.no_grad():
        Zw = torch.cat([M.aug_outcome(Yw, D), M.aug_design(hmean(Xw), Xw)]); Zl = torch.cat([M.aug_outcome(Yl, D), M.aug_design(hmean(Xl), Xl)])
    return t, Zw, Zl, len(O), len(Dq)

