"""notes/68a §6, stage 2 (decided AFTER seeing stage 1, ref_A.json; labelled as such): does u_ref keep moving?
(a) CMA-ES continued from x_ref: sigma0 0.01, popsize 32, 200,000 evaluations, seed 6804;
(b) CMA-ES (sigma0 0.02, popsize 32, 60,000 evaluations, seed 6805) from each of the 3 best L-BFGS end points other than P.
Writes the stage-2 results into ref_A.json under "stage2" and updates u_ref / x_ref if improved (stage-1 fields kept).
usage: python -B ref_stage2.py WORKCOPY REF.json"""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); REF = os.path.abspath(sys.argv[2])
os.chdir(W); sys.path.insert(0, W)
import numpy as np, torch


def main():
    import cma
    from pmpbo import mopta08_bin as MB
    from pmpbo.task import Task, TaskConfig
    r = json.load(open(REF))
    t = Task(TaskConfig(problem="MOPTA08", g="chebyshev", a="bump", a_coords=tuple(r["a_coords"]), held_back=None, lam=r["lam"]))
    assert t.cfg.key() == r["key"]
    s = t.s

    def U(P):
        with torch.no_grad():
            return t.U(torch.as_tensor(np.asarray(P), dtype=torch.double).reshape(-1, t.D)).numpy()

    def run(x0, sig, fe, seed, label):
        tt, c0 = time.time(), MB.n_calls()
        es = cma.CMAEvolutionStrategy(np.asarray(x0), sig, {"bounds": [0, 1], "popsize": 32, "maxfevals": fe, "seed": seed, "verbose": -9})
        while not es.stop():
            P = es.ask(); es.tell(P, (-U(P)).tolist())
        xb = np.clip(es.result.xbest, 0, 1); u = float(U(xb)[0])
        out = {"label": label, "u": u, "u_start": float(U(x0)[0]), "x": xb.tolist(), "evals": int(es.result.evaluations),
               "wall_s": time.time() - tt, "calls": MB.n_calls() - c0, "stop": str(es.stop())}
        print(json.dumps({k: v for k, v in out.items() if k != "x"}), flush=True)
        return out

    st2 = r.get("stage2", [])
    done = {e["label"] for e in st2}
    jobs = [("CMA2_from_ref", r["x_ref"], 0.01, 200000, 6804)]
    ends = sorted([e for e in r["starts"] if e["label"] not in ("P", "CMA")], key=lambda e: -e["u"])[:3]
    jobs += [(f"CMA_from_{e['label']}", e["x"], 0.02, 60000, 6805) for e in ends]
    for label, x0, sig, fe, seed in jobs:
        if label in done:
            continue
        st2.append(run(x0, sig, fe, seed, label)); r["stage2"] = st2
        json.dump(r, open(REF, "w"), indent=1)
    best = max([{"u": r["u_ref"], "x": r["x_ref"]}] + st2, key=lambda e: e["u"])
    r["stage2_summary"] = {"u_ref_stage1": r.get("u_ref_stage1", r["u_ref"]), "u_ref_new": best["u"],
                           "moved_s": (best["u"] - r.get("u_ref_stage1", r["u_ref"])) / s,
                           "gaps_s": {e["label"]: (best["u"] - e["u"]) / s for e in st2}}
    r.setdefault("u_ref_stage1", r["u_ref"]); r["u_ref"], r["x_ref"] = best["u"], best["x"]
    r["pkg_gap_s"] = (r["u_ref"] - r["u_pkg"]) / s
    json.dump(r, open(REF, "w"), indent=1)
    print(json.dumps(r["stage2_summary"]), flush=True)


if __name__ == "__main__":
    main()
