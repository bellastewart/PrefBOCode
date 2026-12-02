"""RE41 oracle non-monotonicity diagnosis: rebuild A from the frozen Task, check z = A x_rec vs z_opt, parts, trajectories."""
import sys, json, glob, numpy as np, torch
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed')
sys.dont_write_bytecode = True
from pmpbo.task import Task, TaskConfig
RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
for L in (20, 50):
    fs = sorted(glob.glob(f'{RUNS}/v7_embed_heldout/RE41_*_L{L}_*__pbo_v3_oracleA_knownS__b100__s*.json'), key=lambda f: int(f.split('__s')[-1][:-5]))
    j0 = json.load(open(fs[0])); c = dict(j0['task']); c['a_coords'] = tuple(c['a_coords']); T = Task(TaskConfig(**c)); A = T.A
    xo = torch.tensor(j0['x_opt']).double(); zo = A @ xo
    print(f'--- RE41 L{L}: A shape {tuple(A.shape)}, row sums {A.sum(1).numpy().round(3)}, group sizes {(A>0).sum(1).tolist()}')
    print('  z_opt', zo.numpy().round(3), ' x_opt[S]', xo[:3].numpy().round(3), ' A[:3,:3] diag', A[[0,1,2],[0,1,2]].numpy().round(3))
    for f in fs:
        j = json.load(open(f)); s = j['noise_scale_s']; x = torch.tensor(j['final']['x_rec']).double(); z = A @ x
        assert j['task']['lift_seed'] == 0 and j['task']['lift_d'] == L
        U = float(T.U(x[None])); r = (j['u_opt'] - U) / s
        traj = [round(ck['regret'] / s, 2) for ck in j['checkpoints']]
        e = j['checkpoints'][-1]['embed']
        print(f"  s{j['seed']}: r {r:.2f} (log {j['final']['regret']/s:.2f}; gh {j['final']['regret_gh']/s:.2f} a {j['final']['regret_a']/s:.2f}) "
              f"|z-zopt|inf {float((z-zo).abs().max()):.3f} argmax {int((z-zo).abs().argmax())}  xS {x[:3].numpy().round(2)}  traj {traj}  ls_e {e['ls_e']} share_A {e['share_A']:.3f}")
