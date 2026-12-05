"""Task lines for the hidim pilot from the screening rows (PREREG §4). Only rows with mopta_rule = True.
usage: python make_tasks.py NAME [NAME ...]   -> drivers/hidim/tasks/<NAME>.main.tasks (Joint, PBO) and <NAME>.btr.tasks (Staged)"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = "/pscratch/sd/i/istewart/prefbo_runs/v14_hidim"
MAIN = ["ours_v3_knownS", "ours_v3", "pbo_v3_knownS", "pbo_v3"]
BTR = ["bope_then_refine_knownS", "bope_then_refine"]
os.makedirs(os.path.join(D, "tasks"), exist_ok=True)
for name in sys.argv[1:]:
    rows = json.load(open(os.path.join(D, "screen", f"{name}.json")))
    ok = [r for r in rows if r.get("mopta_rule")]
    if not ok:
        print(name, "does not pass the gate; no tasks"); continue
    r = ok[0]
    base = (f"--problem {name} --g chebyshev --a bump --a-coords {' '.join(map(str, r['a_coords']))} --held-back none "
            f"--lam {r['lam']:g} --target-err 0.3")
    for tag, meths in (("main", MAIN), ("btr", BTR)):
        lines = [f"{base} --method {m} --seed {s} --budget 100 --checkpoint-every 10 --out {OUT}/{name}"
                 for m in meths for s in range(10)]
        open(os.path.join(D, "tasks", f"{name}.{tag}.tasks"), "w").write("\n".join(lines) + "\n")
    print(name, "lam", r["lam"], "coords", r["a_coords"], "-> 60 lines")
