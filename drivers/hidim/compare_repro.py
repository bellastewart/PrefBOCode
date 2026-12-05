"""Repro gate: compare a rerun log with the original (queries, checkpoints, final). usage: compare_repro.py NEW OLD"""
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
same_q = a["queries"] == b["queries"]
same_cp = [c.get("U_rec") for c in a["checkpoints"]] == [c.get("U_rec") for c in b["checkpoints"]]
print(json.dumps({"new": sys.argv[1].split("/")[-1], "queries_identical": same_q, "n_queries": len(a["queries"]),
                  "checkpoint_U_rec_identical": same_cp, "final_identical": a["final"] == b["final"],
                  "final_regret_new": a["final"]["regret"], "final_regret_old": b["final"]["regret"],
                  "counts": [a["counts"], b["counts"]], "code_version": [a["code_version"], b["code_version"]],
                  "u_opt_s_equal": (a["u_opt"], a["noise_scale_s"]) == (b["u_opt"], b["noise_scale_s"])}))
