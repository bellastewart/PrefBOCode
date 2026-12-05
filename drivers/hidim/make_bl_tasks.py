"""Baseline task lines (MPBO, Guess-g, Given-g) for the 19 natural problems, same task lines as make_tasks.py.
Added 2026-12-03 evening on the user's request (Table 1 natural-problem columns). Run from workcopies/v14_hidim_btr,
which matches v8_mopta08_btr where the MOPTA08 baselines ran (same code_version as MOPTA08's Staged runs).
Writes tasks/BL_node{0..3}.tasks, balanced by expected runtime (longest first)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); OUT = "/pscratch/sd/i/istewart/prefbo_runs/v14_hidim"
PROBS = ["HD_MAZDA_SCA"] + [f"HD_CEC_p{i}" for i in (6, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50)]
METHODS = ["bope", "residual_two_phase_lin_knownS", "residual_two_phase_lin", "residual_two_phase_trueg_knownS", "residual_two_phase_trueg"]
EST = {"HD_MAZDA_SCA": 100, "HD_CEC_p34": 105, "HD_CEC_p35": 125, "HD_CEC_p36": 140, "HD_CEC_p37": 115, "HD_CEC_p38": 118,
       "HD_CEC_p39": 117, "HD_CEC_p40": 66, "HD_CEC_p41": 68, "HD_CEC_p42": 38, "HD_CEC_p43": 45}
lines = []
for name in PROBS:
    r = [r for r in json.load(open(os.path.join(D, "screen", f"{name}.json"))) if r.get("mopta_rule")][0]
    base = (f"--problem {name} --g chebyshev --a bump --a-coords {' '.join(map(str, r['a_coords']))} --held-back none "
            f"--lam {r['lam']:g} --target-err 0.3")
    for m in METHODS:
        for s in range(10):
            lines.append((EST.get(name, 15), f"{base} --method {m} --seed {s} --budget 100 --checkpoint-every 10 --out {OUT}/{name}"))
lines.sort(key=lambda t: -t[0]); bins = [[0, []] for _ in range(4)]
for est, l in lines:
    b = min(bins, key=lambda b: b[0]); b[0] += est; b[1].append(l)
for i, (tot, ls) in enumerate(bins):
    open(os.path.join(D, "tasks", f"BL_node{i}.tasks"), "w").write("\n".join(ls) + "\n")
    print(f"node{i}: {len(ls)} runs, {tot/60:.0f} run-hours")
