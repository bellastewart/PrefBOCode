"""Write tasks/TTM.tasks: MOPTA08, g = target_then_min (targets fixed in screen_mopta08_ttm.py), a = bump on 0 1 2,
lambda from the cell-A screening row, all 11 arms, seeds 10-19 (the replications reported for MOPTA08), budget 100.
Each line: WORKCOPY|run arguments. MOCHI-Joint and PBO arms use v15_ttm (copy of v14_hidim), all others v15_ttm_btr
(copy of v14_hidim_btr), as in the Chebyshev runs. Plus one Chebyshev pbo_v3 seed-10 run in v15_ttm as a code check
against v9_mopta08_full/threeq (the --g-params option must not change anything when unused)."""
import json, sys
D = "/pscratch/sd/i/istewart/prefbo_runs"; W = f"{D}/workcopies"
rows = [r for r in json.load(open(f"{D}/drivers/mopta08_ttm/screen_rows.json")) if r.get("prereg_pass")]
if not rows:
    sys.exit("no passing screening row")
lam = rows[0]["lam"]; coords = " ".join(map(str, rows[0]["a_coords"]))
GP = '\'{"targets":[1.110,1.091]}\''
main = ["pbo_v3", "pbo_v3_knownS", "ours_v3", "ours_v3_knownS"]
btr = ["bope_then_refine", "bope_then_refine_knownS", "bope", "residual_two_phase_lin", "residual_two_phase_lin_knownS",
       "residual_two_phase_trueg", "residual_two_phase_trueg_knownS"]
L = []
for m in main + btr:
    wc = f"{W}/v15_ttm" if m in main else f"{W}/v15_ttm_btr"
    for s in range(10, 20):
        L.append(f"{wc}|--problem MOPTA08 --g target_then_min --g-params {GP} --a bump --a-coords {coords} --held-back none "
                 f"--lam {lam:g} --target-err 0.3 --method {m} --seed {s} --budget 100 --checkpoint-every 10 --out {D}/v15_mopta08_ttm/runs")
L.append(f"{W}/v15_ttm|--problem MOPTA08 --g chebyshev --a bump --a-coords 0 1 2 --held-back none --lam 1.31 --target-err 0.3 "
         f"--method pbo_v3 --seed 10 --budget 100 --checkpoint-every 10 --out {D}/v15_mopta08_ttm/codecheck")
open(f"{D}/drivers/mopta08_ttm/TTM.tasks", "w").write("\n".join(L) + "\n")
print(len(L), "runs; lambda", lam, "coords", coords)
