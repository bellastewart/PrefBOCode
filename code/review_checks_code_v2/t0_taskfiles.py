"""Task-file audit: output-path collisions, arms, seeds per (task, method)."""
import sys, glob, shlex, collections, hashlib, json
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521")
from pmpbo.run import build_parser
from pmpbo.task import TaskConfig
for f in sorted(glob.glob("/global/u2/i/istewart/prefBO/results_v2/slurm_tasks/*.tasks")):
    paths = collections.Counter(); arms = collections.defaultdict(set)
    for line in open(f):
        if not line.strip(): continue
        a = build_parser().parse_args(shlex.split(line))
        t = TaskConfig(problem=a.problem, g=a.g, a=a.a, a_coords=tuple(a.a_coords), lam=a.lam, pad_d=a.pad_d, sim_noise=a.sim_noise, tie_nu=a.tie_nu, flip_prob=a.flip_prob, target_err=a.target_err, lift_d=a.lift_d)
        p = f"{a.out}/{t.short()}__{a.method}__b{a.budget}__s{a.seed}.json"
        paths[p] += 1
        arm = (a.out.split('/')[-1], a.problem, a.a, tuple(a.a_coords) if a.a=='bump' else None, a.lam, a.lift_d, a.target_err, a.budget, a.n_init_sim, a.c_D, a.checkpoint_every, a.threads)
        arms[arm].add((a.method, a.seed))
    print("==", f.split('/')[-1], "lines", sum(paths.values()), "unique paths", len(paths), "collisions", sum(1 for v in paths.values() if v > 1))
    for arm, ms in sorted(arms.items(), key=str):
        by = collections.defaultdict(list)
        for m, s in ms: by[m].append(s)
        print("  ", arm, {m: len(v) for m, v in sorted(by.items())})
