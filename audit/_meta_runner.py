"""Subprocess driver used by the audit's rerun (F) and metamorphic (H) checks.

Runs inside a SNAPSHOT of the code directory (cwd = snapshot, so ``import pmpbo`` is the snapshot).
It never touches the original code directory.

    python _meta_runner.py spec.json

spec = {"mode": "rerun" | "meta" | "direct", "threads": 1, "jobs": [...], "transform": ..., "out": dir}
"""
from __future__ import annotations

import json
import os
import sys
import traceback

spec = json.load(open(sys.argv[1]))
thr = str(spec.get("threads", 1))
os.environ["OMP_NUM_THREADS"] = thr
os.environ["MKL_NUM_THREADS"] = thr
sys.path.insert(0, os.getcwd())

import numpy as np  # noqa: E402
import torch  # noqa: E402

torch.set_num_threads(int(thr))

PERM_SEED = 4242


def apply_transform(name: str | None) -> None:
    """Monkeypatch the snapshot's task / human / engine. Each transform leaves the decision problem
    equivalent; see audit/README.md, check H."""
    if not name or name in ("base", "lam0"):
        return
    import pmpbo.hidden as hidden
    from pmpbo.human import Human
    from pmpbo.task import Task

    if name == "perm":  # relabel design coordinates: U'(x) = U(x[perm]) on the native coordinates
        orig = Task._h_araw

        def h_araw(self, Xn):
            perm = torch.randperm(Xn.shape[-1], generator=torch.Generator().manual_seed(PERM_SEED))
            if bool((perm == torch.arange(Xn.shape[-1])).all()):
                perm = perm.roll(1)
            return orig(self, Xn[..., perm])

        Task._h_araw = h_araw
    elif name in ("lam0_a", "const_a"):  # lam0_a: replace a by garbage (lambda = 0); const_a: a + c
        orig_a = hidden.a_held_back
        if name == "lam0_a":
            hidden.a_held_back = lambda y: 1000.0 * torch.sin(37.0 * orig_a(y)) + 5.0
        else:
            hidden.a_held_back = lambda y: orig_a(y) + 0.37
    elif name == "const_g":
        for k, f in list(hidden.G_FUNCS.items()):
            hidden.G_FUNCS[k] = (lambda f_: lambda Y, **kw: f_(Y, **kw) + 0.37)(f)
    elif name == "flip_y":  # sign convention of the outcomes: the method sees y' = 1 - y; the human's g is mirrored
        orig = Task._h_araw

        def h_araw(self, Xn):
            h, a = orig(self, Xn)
            return 1.0 - h, a

        Task._h_araw = h_araw
        for k, f in list(hidden.G_FUNCS.items()):
            hidden.G_FUNCS[k] = (lambda f_: lambda Y, **kw: f_(1.0 - Y, **kw))(f)
    elif name == "swap":  # present the two items of every model-chosen comparison in the opposite order; the human answers consistently
        orig_draw = Human._draw

        def draw(self, delta):
            if getattr(self, "_swap_next", False):
                self._swap_next = False
                r = dict(orig_draw(self, -delta))  # same uniform draw, original orientation ...
                r["label"] = 1 - r["label"]  # ... reported for the swapped presentation
                return r
            return orig_draw(self, delta)

        Human._draw = draw
        from pmpbo.methods.core import Engine

        orig_opt = Engine._optimize

        def opt(self, acq, q):
            c = orig_opt(self, acq, q)
            if q == 2:
                self.human._swap_next = True
                return c.flip(0)
            return c

        Engine._optimize = opt
        try:
            from pmpbo.methods.v2 import V2Engine

            orig_plan = V2Engine.plan

            def plan(self):
                p = orig_plan(self)
                for k in ("D", "O"):
                    if k in p and isinstance(p[k], tuple):
                        p[k] = (p[k][1], p[k][0])
                if p.get("O_hyp") is not None:
                    h = p["O_hyp"]
                    p["O_hyp"] = (h[1], h[0], *h[2:])
                self.human._swap_next = True
                return p

            V2Engine.plan = plan
        except ImportError:
            pass
    else:
        raise ValueError(name)


def main() -> None:
    mode = spec["mode"]
    res = []
    if mode == "rerun":
        from pmpbo.run import run_one

        for job in spec["jobs"]:
            try:
                res.append({"id": job["id"], "path": run_one({**job["cli"], "out": spec["out"], "overwrite": True})})
            except Exception as e:  # noqa: BLE001
                res.append({"id": job["id"], "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()[-1500:]})
    elif mode == "meta":
        apply_transform(spec["transform"])
        from pmpbo.methods import MethodConfig, run
        from pmpbo.task import TaskConfig

        for job in spec["jobs"]:
            path = os.path.join(spec["out"], job["id"] + ".json")
            if os.path.exists(path):
                res.append({"id": job["id"], "path": path})
                continue
            try:
                log = run(job["method"], TaskConfig(**job["task"]), MethodConfig(name=job["method"], **job.get("mcfg", {})), job["budget"], job["seed"])
                log["threads"], log["transform"] = int(thr), spec["transform"]
                with open(path + ".tmp", "w") as f:
                    json.dump(log, f)
                os.replace(path + ".tmp", path)
                res.append({"id": job["id"], "path": path})
            except Exception as e:  # noqa: BLE001
                res.append({"id": job["id"], "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()[-1500:]})
    elif mode == "probe":  # the code's own task objects, evaluated at random designs (compared with the audit's truth)
        from pmpbo.scoring import OPT_FILE
        from pmpbo.task import Task, TaskConfig
        from pmpbo.util import read_json

        optima = read_json(OPT_FILE)
        res = {}
        gen = torch.Generator().manual_seed(spec.get("seed", 0))
        for key, tdict in spec["tasks"].items():
            try:
                t = Task(TaskConfig(**tdict))
                X = torch.rand(64, t.D, generator=gen, dtype=torch.double)
                X[:8] = (X[:8] > 0.5).double()  # some vertices
                with torch.no_grad():
                    out = {"x": X.tolist(), "U": t.U(X).tolist(), "h": t.h(X).tolist(), "a": t.a(X).tolist(), "s": t.s, "c_a": t.c_a, "std_g": t.std_g,
                           "A": None if getattr(t, "A", None) is None else t.A.tolist(), "D": t.D, "key": t.cfg.key()}
                o = optima.get(t.cfg.key())
                if o:
                    out["u_opt"], out["x_opt"] = o["u_opt"], o["x_opt_native"]
                res[key] = out
            except Exception as e:  # noqa: BLE001
                res[key] = {"error": f"{type(e).__name__}: {e}"}
    elif mode == "direct":  # exact task-level and human-level properties, evaluated with the snapshot's own classes
        from pmpbo.human import Human
        from pmpbo.methods import REGISTRY
        from pmpbo.scoring import Scorer
        from pmpbo.task import Task, TaskConfig

        out = {"registry": sorted(REGISTRY), "default_target_err": TaskConfig().target_err}
        gen = torch.Generator().manual_seed(spec.get("seed", 0))
        prob = spec.get("problem", "RE37")
        for lam in (0.0, 1.0):
            nat = Task(TaskConfig(problem=prob, lam=lam))
            d = nat.d_native
            pad = Task(TaskConfig(problem=prob, lam=lam, pad_d=d + 3))
            X = torch.rand(512, d, generator=gen, dtype=torch.double)
            P1 = torch.cat([X, torch.rand(512, 3, generator=gen, dtype=torch.double)], -1)
            P2 = torch.cat([X, torch.rand(512, 3, generator=gen, dtype=torch.double)], -1)
            with torch.no_grad():
                un, u1, u2 = nat.U(X), pad.U(P1), pad.U(P2)
            out[f"pad_U_maxdiff_lam{lam:g}"] = float(max((un - u1).abs().max(), (un - u2).abs().max()))
            out[f"pad_uopt_diff_lam{lam:g}"] = Scorer(pad).u_opt - Scorer(nat).u_opt
            out[f"u_opt_lam{lam:g}"] = Scorer(nat).u_opt
            out[f"s_lam{lam:g}"], out[f"c_a_lam{lam:g}"] = nat.s, nat.c_a
            out[f"task_lam{lam:g}"] = nat.cfg.to_dict()
            out[f"probe_x_lam{lam:g}"], out[f"probe_U_lam{lam:g}"] = X[:64].tolist(), un[:64].tolist()
            with torch.no_grad():
                out[f"probe_h_lam{lam:g}"] = nat.h(X[:64]).tolist()
            # human: order symmetry and orientation on random pairs
            A, Bx = X[:256], X[256:]
            h1, h2 = Human(nat, 123), Human(nat, 123)
            l_ab = [h1.compare_designs(a, b)["label"] for a, b in zip(A, Bx)]
            l_ba = [h2.compare_designs(b, a)["label"] for a, b in zip(A, Bx)]
            with torch.no_grad():
                du = ((nat.U(A) - nat.U(Bx)) / nat.s).tolist()
            out[f"human_lam{lam:g}"] = {"l_ab": l_ab, "l_ba": l_ba, "delta_over_s": du}
        # lambda = 0: design-comparison labels must not depend on a
        import pmpbo.hidden as hidden

        t0 = Task(TaskConfig(problem=prob, lam=0.0))
        X = torch.rand(600, t0.d_native, generator=gen, dtype=torch.double)
        hA = Human(t0, 7)
        la = [hA.compare_designs(a, b)["label"] for a, b in zip(X[:300], X[300:])]
        orig_a = hidden.a_held_back
        hidden.a_held_back = lambda y: 1000.0 * torch.sin(37.0 * orig_a(y)) + 5.0
        hB = Human(Task(TaskConfig(problem=prob, lam=0.0)), 7)
        lb = [hB.compare_designs(a, b)["label"] for a, b in zip(X[:300], X[300:])]
        hidden.a_held_back = orig_a
        out["lam0_labels_changed_by_a"] = int(sum(a != b for a, b in zip(la, lb)))
        # outcome comparisons must not depend on a (lambda = 1): same y pairs, garbage a
        t1 = Task(TaskConfig(problem=prob, lam=1.0))
        Y = torch.rand(600, t1.m, generator=gen, dtype=torch.double)
        hA = Human(t1, 9)
        la = [hA.compare_outcomes(a, b)["label"] for a, b in zip(Y[:300], Y[300:])]
        hidden.a_held_back = lambda y: 1000.0 * torch.sin(37.0 * orig_a(y)) + 5.0
        hB = Human(Task(TaskConfig(problem=prob, lam=1.0)), 9)
        lb = [hB.compare_outcomes(a, b)["label"] for a, b in zip(Y[:300], Y[300:])]
        hidden.a_held_back = orig_a
        out["outcome_labels_changed_by_a"] = int(sum(a != b for a, b in zip(la, lb)))
        res = out
    with open(spec["result"], "w") as f:
        json.dump(res, f)


if __name__ == "__main__":
    main()
