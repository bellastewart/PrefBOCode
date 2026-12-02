#!/usr/bin/env python
"""Healthy-trace acceptance test of the named baselines (NAMED_LEDGER entry 3; written BEFORE any validation run).
    python acceptance_named.py LOG.json [...]      one line per run; exit 1 if any run fails
theiner_ar1_* (adapted from DEV_LEDGER entry 16; the plausible-set criterion T3 has no counterpart under EUBO and is
replaced by a repeat criterion):
  A0  100 design comparisons, N_S = 2(D+1) + 50 simulations, all before the first comparison, 0 fit exceptions
  A1  share of design duels whose two designs are > 0.9 apart in sup norm          <= 0.40
  A2  longest streak of consecutive far (> 0.9) duels sharing a design with the previous duel   <= 5
  A3  share of the last 50 duels repeating an earlier pair (both designs within 1e-3, either order)  <= 0.50
  A4  median posterior sd of the chosen pair's difference, duels 91-100  <= 0.5 x its median over duels 1-10
  A5  max regret at 70..100 <= regret at 60 + 1.0 s
  A6  unmeasured (a) part of the final regret <= 3.0 s   [known-S arms and the native task only; reported otherwise]
boap_* :
  B0  100 property comparisons, no design / outcome comparison, N_S = 2(D+1) + 50, 0 fit exceptions
  B1  share of Thompson proposals duplicating an evaluated design <= 0.20
  B2  rank-GP correlation with the true a on the test set at the end >= 0.5   [known-S arms and the native task only]
  B3  the method optimises its own target: proxy value of the final recommendation >= 95th percentile of the proxy over
      4,096 Sobol designs (evaluation only)
"""
import json, os, sys
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named")
import numpy as np, torch

def check(path):
    L = json.load(open(path)); s = L["noise_scale_s"]; name = L["method"]["name"]; D = len(L["final"]["x_rec"])
    native = L["task"].get("lift_d") is None; ks = "knownS" in name
    cp = {c["n_human"]: c for c in L["checkpoints"]}
    v, lim = {}, {}
    if name.startswith("theiner"):
        Q = [q for q in L["queries"] if q["type"] == "D"]; R = L["rounds"]
        v["A0"] = float(not (len(Q) == 100 and L["counts"]["S"] == 2 * (D + 1) + 50 and L["schedule"].startswith("S" * L["counts"]["S"] + "D") and L["fit_failures"] == 0)); lim["A0"] = 0
        dist = [max(abs(a - b) for a, b in zip(q["x1"], q["x2"])) for q in Q]; far = [x > 0.9 for x in dist]
        st = best = 0
        for i in range(1, len(Q)):
            sh = Q[i]["x1"] in (Q[i-1]["x1"], Q[i-1]["x2"]) or Q[i]["x2"] in (Q[i-1]["x1"], Q[i-1]["x2"])
            st = st + 1 if (far[i] and sh) else 0; best = max(best, st)
        X1 = torch.tensor([q["x1"] for q in Q]); X2 = torch.tensor([q["x2"] for q in Q])
        rep = 0
        for i in range(50, 100):
            same = ((X1[:i] - X1[i]).abs().amax(-1) < 1e-3) & ((X2[:i] - X2[i]).abs().amax(-1) < 1e-3)
            swap = ((X1[:i] - X2[i]).abs().amax(-1) < 1e-3) & ((X2[:i] - X1[i]).abs().amax(-1) < 1e-3)
            rep += bool((same | swap).any())
        u = [r["u_D"] for r in R]
        v.update(A1=sum(far) / len(Q), A2=best, A3=rep / 50, A4=float(np.median(u[90:100]) / max(np.median(u[:10]), 1e-12)),
                 A5=max(cp[n]["regret"] for n in (70, 80, 90, 100)) / s - cp[60]["regret"] / s, A6=cp[100]["regret_a"] / s)
        lim.update(A1=0.40, A2=5, A3=0.50, A4=0.5, A5=1.0, A6=3.0 if (ks or native) else float("inf"))
    else:
        c = L["counts"]
        v["B0"] = float(not (c["N_P"] == 100 and c["N_O"] == c["N_D"] == 0 and c["N_S"] == 2 * (D + 1) + 50 and L["fit_failures"] == 0)); lim["B0"] = 0
        v["B1"] = L["baseline_settings"]["duplicate_proposals"] / max(len(L["rounds"]), 1); lim["B1"] = 0.20
        v["B2"] = -cp[100]["diag"]["corr_a_rank"]; lim["B2"] = -0.5 if (ks or native) else float("inf")
        from pmpbo.task import Task, TaskConfig
        from pmpbo.problems import sobol
        from pmpbo.methods.named_common import make_proxy
        t = L["task"]; tc = TaskConfig(**{**t, "a_coords": tuple(t["a_coords"])}); task = Task(tc)
        with torch.no_grad():
            pv = make_proxy(L["baseline_settings"]["proxy"], task)(task.h(sobol(4096, D, 777)))
        v["B3"] = -(cp[100]["proxy_rec"] - float(torch.quantile(pv, 0.95))); lim["B3"] = 0.0
    ok = {k: v[k] <= lim[k] for k in v}
    print(name, "lift_d", L["task"].get("lift_d"), "seed", L["seed"], "| R100 %.2f = gh %.2f + a %.2f |" % (cp[100]["regret"] / s, cp[100]["regret_gh"] / s, cp[100]["regret_a"] / s),
          " ".join(f"{k}={v[k]:.2f}{'' if ok[k] else ' FAIL'}" for k in v), "|", "PASS" if all(ok.values()) else "FAIL", flush=True)
    return all(ok.values())

if __name__ == "__main__":
    sys.exit(0 if all([check(p) for p in sys.argv[1:]]) else 1)
