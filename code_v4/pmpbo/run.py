"""CLI: one run -> one JSON log.

    python -m pmpbo.run --problem RE37 --g chebyshev --a held_back --lam 1 --method ours_two_phase --seed 0 --budget 60 --out results/x

The JSON contains the full task and method configuration, library versions,
every query, every checkpoint and the timing split.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sequence", default=None, help="v4: run the method on a whole SEQUENCE of problems (pmpbo/sequence.py); "
                   "--budget is per problem; task options (--problem, --a, ...) are ignored. Methods: any single-problem "
                   "method (from scratch on every problem) or a transfer method of sequence.SEQ_METHODS")
    p.add_argument("--problem", default="RE37")
    p.add_argument("--g", default="chebyshev", choices=["chebyshev", "target_then_min", "priority"])
    p.add_argument("--a", default="held_back", choices=["held_back", "synthetic", "bump", "none"])
    p.add_argument("--a-coords", type=int, nargs="*", default=[0, 1])
    p.add_argument("--lam", type=float, default=1.0)
    p.add_argument("--pad-d", type=int, default=None)
    p.add_argument("--sim-noise", type=float, default=0.0)
    p.add_argument("--tie-nu", type=float, default=0.0)
    p.add_argument("--flip-prob", type=float, default=0.0)
    p.add_argument("--target-err", type=float, default=0.3, help="noise rule: error rate among top-10%% designs (pilot: 0.2)")
    p.add_argument("--lift-d", type=int, default=None, help="lifted problem h(x) = h0(A x) with x in [0,1]^lift_d")
    p.add_argument("--c-S", type=float, default=0.5, dest="c_S")
    p.add_argument("--c-O", type=float, default=1.0, dest="c_O")
    p.add_argument("--c-D", type=float, default=1.0, dest="c_D")
    p.add_argument("--method", required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--budget", type=int, default=60, help="human comparisons N_O + N_D")
    p.add_argument("--sim-every", type=int, default=2)
    p.add_argument("--n-init-sim", type=int, default=None)
    p.add_argument("--frac-outcome", type=float, default=0.5)
    p.add_argument("--checkpoint-every", type=int, default=5)
    p.add_argument("--threads", type=int, default=1)
    p.add_argument("--out", default="results/default")
    p.add_argument("--overwrite", action="store_true")
    return p


def run_one(args_dict: dict) -> str:
    """Run a single configuration (dict of CLI-style options); returns the output path."""
    a = argparse.Namespace(**{**vars(build_parser().parse_args(["--method", args_dict["method"]])), **args_dict})
    os.environ.setdefault("OMP_NUM_THREADS", str(a.threads))
    import torch

    torch.set_num_threads(a.threads)
    from pmpbo.methods import MethodConfig, run
    from pmpbo.task import TaskConfig

    tcfg = TaskConfig(problem=a.problem, g=a.g, a=a.a, a_coords=tuple(a.a_coords), lam=a.lam, pad_d=a.pad_d,
                      sim_noise=a.sim_noise, tie_nu=a.tie_nu, flip_prob=a.flip_prob, target_err=a.target_err, lift_d=a.lift_d)
    mcfg = MethodConfig(name=a.method, sim_every=a.sim_every, n_init_sim=a.n_init_sim, frac_outcome=a.frac_outcome,
                        checkpoint_every=a.checkpoint_every, c_S=a.c_S, c_O=a.c_O, c_D=a.c_D)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tag = f"seq-{a.sequence}" if a.sequence else tcfg.short()
    path = out / f"{tag}__{a.method}__b{a.budget}__s{a.seed}.json"
    if path.exists() and not a.overwrite:
        return str(path)
    try:
        if a.sequence:
            from pmpbo.sequence import run_sequence

            log = run_sequence(a.sequence, a.method, mcfg, a.budget, a.seed)
        else:
            log = run(a.method, tcfg, mcfg, a.budget, a.seed)
    except Exception as e:  # noqa: BLE001  review notes/12, item 1: leave a failure record, never an empty cell
        import traceback

        with open(str(path)[: -len(".json")] + ".failed", "w") as f:
            json.dump({"task": tcfg.to_dict(), "task_key": ("sequence:" + a.sequence) if a.sequence else tcfg.key(), "method": a.method, "seed": a.seed, "budget": a.budget,
                       "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()}, f)
        raise
    failed = Path(str(path)[: -len(".json")] + ".failed")
    if failed.exists():
        failed.unlink()
    log["cli"] = {k: v for k, v in vars(a).items()}
    log["threads"] = a.threads
    tmp = str(path) + ".tmp"
    with open(tmp, "w") as f:
        json.dump(log, f)
    os.replace(tmp, path)
    return str(path)


if __name__ == "__main__":
    print(run_one(vars(build_parser().parse_args())))
