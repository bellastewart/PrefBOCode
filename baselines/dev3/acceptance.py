#!/usr/bin/env python
"""Trace acceptance test for the round-3 arms (DEV_LEDGER entry 16; written BEFORE the validation runs).
    python acceptance.py LOG.json [LOG.json ...]     -> one line per run, PASS / FAIL per criterion; exit code 1 if any run fails
Criteria (design duels of the run; d = sup-norm distance between the two designs of a duel):
  T1  share of design duels with d > 0.9                                   <= 0.40
  T2  longest streak of consecutive design duels that are d > 0.9 AND share a design with the previous duel   <= 5
  T3  plausible set / candidate set at the 50th and at the last design duel <= 0.50
  T4  largest pair uncertainty at the last design duel                      <= 0.5 x its value at the 5th
  T5  max regret over the checkpoints at 70..100                            <= regret at 60 + 1.0 s
  T6  unmeasured (a) part of the final regret                               <= 3.0 s
"""
import json, sys

def check(path):
    L = json.load(open(path)); s = L["noise_scale_s"]
    D = [q for q in L["queries"] if q["type"] == "D"]
    R = [r for r in L["rounds"] if r["action"] == "D"]
    dist = [max(abs(a - b) for a, b in zip(q["x1"], q["x2"])) for q in D]
    far = [d > 0.9 for d in dist]
    streak = best = 0
    for i in range(1, len(D)):
        shares = D[i]["x1"] in (D[i - 1]["x1"], D[i - 1]["x2"]) or D[i]["x2"] in (D[i - 1]["x1"], D[i - 1]["x2"])
        streak = streak + 1 if (far[i] and shares) else 0
        best = max(best, streak)
    cp = {c["n_human"]: c for c in L["checkpoints"]}
    v = {"T1": sum(far) / len(D), "T2": best,
         "T3": max(R[min(49, len(R) - 1)]["n_plausible"] / R[min(49, len(R) - 1)]["n_cand"], R[-1]["n_plausible"] / R[-1]["n_cand"]),
         "T4": R[-1]["u_D"] / max(R[4]["u_D"], 1e-12),
         "T5": max(cp[n]["regret"] for n in (70, 80, 90, 100)) / s - cp[60]["regret"] / s,
         "T6": cp[100]["regret_a"] / s}
    lim = {"T1": 0.40, "T2": 5, "T3": 0.50, "T4": 0.5, "T5": 1.0, "T6": 3.0}
    ok = {k: v[k] <= lim[k] for k in v}
    print(L["method"]["name"], "lift_d", L["task"].get("lift_d"), "seed", L["seed"], "| R100 %.2f = gh %.2f + a %.2f |" % (cp[100]["regret"] / s, cp[100]["regret_gh"] / s, cp[100]["regret_a"] / s),
          " ".join(f"{k}={v[k]:.2f}{'' if ok[k] else ' FAIL'}" for k in v), "|", "PASS" if all(ok.values()) else "FAIL", flush=True)
    return all(ok.values())

if __name__ == "__main__":
    res = [check(p) for p in sys.argv[1:]]
    sys.exit(0 if all(res) else 1)
