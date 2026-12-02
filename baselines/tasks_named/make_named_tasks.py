#!/usr/bin/env python
"""Task files of the named baselines (notes/32). Engineering problems only: the 24 frozen native breadth tasks and the 23
frozen held-out cells of notes/26. One `pmpbo.run` argument line per run.
  N_native.tasks : theiner_ar1_{lin,trueg}, boap_{lin,trueg} x 24 native tasks x seeds 0-19  -> suite_named/
  N_heldout.tasks: boap_{lin,trueg} and boap_knownS_{lin,trueg} x 23 held-out cells x seeds 0-9    -> v5_named/
  N_heldout_theiner_FAILED_ACCEPTANCE.tasks: theiner_ar1{,_knownS}_{lin,trueg} x 23 cells x seeds 0-9 -> v5_named/
      (did not pass the pre-written trace acceptance test at d = 50; NAMED_LEDGER entry 7; manager's decision)"""
import json, os
ROOT = "/global/u2/i/istewart/prefBO"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_N, OUT_H = "/pscratch/sd/i/istewart/prefbo_runs/suite_named", "/pscratch/sd/i/istewart/prefbo_runs/v5_named"
MAIN = ["theiner_ar1_lin", "theiner_ar1_trueg", "boap_lin", "boap_trueg"]
KNOWNS = ["theiner_ar1_knownS_lin", "theiner_ar1_knownS_trueg", "boap_knownS_lin", "boap_knownS_trueg"]


def line(t, method, seed, out):
    ac = f" --a-coords {' '.join(map(str, t['a_coords']))}" if t["a"] == "bump" else ""
    lift = f" --lift-d {t['lift_d']}" if t.get("lift_d") else ""
    return (f"--problem {t['problem']} --g {t['g']} --a {t['a']}{ac} --lam {t['lam']:g}{lift} --target-err 0.3 --method {method} "
            f"--seed {seed} --budget 100 --out {out} --checkpoint-every 10")


breadth = json.load(open(f"{ROOT}/suite/frozen_breadth.json"))["tasks"]
held = json.load(open(f"{ROOT}/results_v5/frozen_heldout.json"))["heldout_cells"]
assert len(breadth) == 24 and len(held) == 23
N = [line(t, m, s, OUT_N) for m in MAIN for t in breadth for s in range(20)]
BOAP = [m for m in MAIN + KNOWNS if m.startswith("boap")]
THEI = [m for m in MAIN + KNOWNS if m.startswith("theiner")]
H = [line(t, m, s, OUT_H) for m in BOAP for t in held for s in range(10)]
HT = [line(t, m, s, OUT_H) for m in THEI for t in held for s in range(10)]
for name, L in (("N_native.tasks", N), ("N_heldout.tasks", H), ("N_heldout_theiner_FAILED_ACCEPTANCE.tasks", HT)):
    open(os.path.join(HERE, name), "w").write("\n".join(L) + "\n")
    print(name, len(L))
