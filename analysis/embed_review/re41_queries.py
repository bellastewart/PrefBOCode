"""RE41 oracle: was the optimum basin (z0 small) ever queried? best queried point regret vs final recommendation."""
import sys, json, glob, torch
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed'); sys.dont_write_bytecode = True
from pmpbo.task import Task, TaskConfig
RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
for L in (20, 50):
  for arm, d in (('pbo_v3_oracleA_knownS', 'v7_embed_heldout'), ('ours_v3_knownS', 'v5_heldout_knownS')):
    fs = sorted(glob.glob(f'{RUNS}/{d}/RE41_*_L{L}_*__{arm}__b100__s*.json'), key=lambda f: int(f.split('__s')[-1][:-5]))
    T = None; out = []
    for f in fs:
        j = json.load(open(f))
        if T is None:
            c = dict(j['task']); c['a_coords'] = tuple(c['a_coords']); T = Task(TaskConfig(**c))
        X = torch.tensor([q[k] for q in j['queries'] if q['type'] == 'D' for k in ('x1', 'x2')]).double()
        with torch.no_grad():
            Z = X @ T.A.T; r = (j['u_opt'] - T.U(X)) / j['noise_scale_s']
        out.append(f"s{j['seed']} fin {j['final']['regret']/j['noise_scale_s']:.2f} bestq {float(r.min()):.2f} nq(z0<.2) {int((Z[:,0]<.2).sum())}/{len(X)}")
    print(f'L{L} {arm}:', ' | '.join(out))
