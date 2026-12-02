"""Post-hoc check of notes/43 finding 4 (no-outcome-comparison arms vs preference-only BO on trusses).
Reads result JSONs directly. Writes runs_posthoc.csv (one row per run, regret in s at n=20 and n=100)."""
import json, glob, os, sys, csv, re
OUT = os.path.dirname(os.path.abspath(__file__))
R = "/pscratch/sd/i/istewart/prefbo_runs"
DIRS = {"C": f"{R}/v5_bopeprobs_C", "B": f"{R}/v5_bopeprobs_B", "H": f"{R}/v5_heldout_knownS", "BR": f"{R}/v5_breadth_knownS"}
rows = []
for blk, d in DIRS.items():
    for f in sorted(glob.glob(d + "/*.json")):
        j = json.load(open(f))
        t, s = j["task"], j["noise_scale_s"]
        cps = {c["n_human"]: c for c in j["checkpoints"]}
        dd = "nat" if t.get("lift_d") is None else str(t["lift_d"])
        r = dict(block=blk, problem=t["problem"], g=t["g"], d=dd, lam=t["lam"], method=j["method"]["name"], seed=j["seed"],
                 budget=j["budget"], s=s, N_S=j["counts"]["N_S"], N_O=j["counts"]["N_O"], N_D=j["counts"]["N_D"],
                 r100=j["final"]["regret"] / s, r20=cps[20]["regret"] / s if 20 in cps else float("nan"),
                 r50=cps[50]["regret"] / s if 50 in cps else float("nan"),
                 cp100_eq_final=abs(cps[100]["regret"] - j["final"]["regret"]) < 1e-12 if 100 in cps else None,
                 NO20=cps[20]["N_O"] if 20 in cps else -1, code=j.get("code_version"), file=f)
        rows.append(r)
with open(f"{OUT}/runs_posthoc.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), "runs")
