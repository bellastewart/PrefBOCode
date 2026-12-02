#!/usr/bin/env python
"""Screening for the sweep blocks (notes/18, part 2). Selection rules are in the docstrings below and in the note; each
block walks a fixed preference order and takes the first candidates whose arms ALL pass. No method is run.

    python screen_sweeps.py B|C|D
"""
import json, os, sys, time
import screen
from screen import screen_one, r3, GS

HERE = os.path.dirname(os.path.abspath(__file__))
FZ = {(t["problem"], t["g"], t["a"]): t for t in json.load(open(os.path.join(HERE, "frozen_breadth.json")))["tasks"]}
rows, chosen = [], []


def run(*a, **k):
    t = time.time()
    try:
        r = screen_one(*a, **k)
    except Exception as e:  # noqa: BLE001
        import traceback; traceback.print_exc()
        r = dict(problem=a[0], g=a[1], a=a[2], a_coords=list(a[3]), lift_d=a[4], error=f"{type(e).__name__}: {e}"[:300], fails=["error"])
        r["pass"] = False
    r["screen_wall_s"] = time.time() - t
    rows.append(r)
    print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k in ("problem", "g", "a_coords", "lift_d", "d", "m", "lam", "cost_s", "cost_min_s", "cost_max_s", "corner_s", "corner_exact", "sdU_s", "uopt_check_s", "pass", "fails", "why", "error", "screen_wall_s")}), flush=True)
    return r


def save(block):
    json.dump(rows, open(os.path.join(HERE, "screening", f"rows_sweep{block}.json"), "w"), indent=1)
    json.dump(chosen, open(os.path.join(HERE, "screening", f"chosen_sweep{block}.json"), "w"), indent=1)


def block_B(n=4):
    """lambda sweep. Order: RE61, RE41, RE35, RE34, RE37, RE33, RE42, RE21 (most outcomes first, untouched problems before
    RE37/RE33); within a problem g = chebyshev, target_then_min, priority; only breadth tasks with the bump a. Arms: lambda =
    {1/4, 1/2, 1, 2, 4} x the matched lambda (3 significant digits). The cost of ignoring a is the swept quantity, so the
    cost rules are waived; every arm must have best corner >= 3 s, 2 <= sd(U)/s <= 30 and an unbeaten cached optimum."""
    for p in ["RE61", "RE41", "RE35", "RE34", "RE37", "RE33", "RE42", "RE21"]:
        for g in GS:
            base = FZ.get((p, g, "bump"))
            if base is None:
                continue
            arms, ok = [], True
            for mult in (0.25, 0.5, 2.0, 4.0):
                r = run(p, g, "bump", (0, 1, 2), None, lam_fixed=r3(mult * base["lam"]))
                r["mult"] = mult
                good = "error" not in r and r["corner_s"] >= 3 and 2 <= r["sdU_s"] <= 30 and r["uopt_check_s"] <= 0.01
                r["sweep_pass"] = good
                arms.append(r)
                if not good:
                    ok = False
                    break
            save("B")
            if ok:
                chosen.append(dict(problem=p, g=g, base=base, arms=arms))
                save("B")
                break
        if len(chosen) >= n:
            break


def block_C(n=3):
    """d_a sweep at matched cost. Order: RE37, RE41, RE34, RE35, RE42 (d >= 4); g order as above; coordinate chains = the four
    rotations of (0, 1, 2, 3) in order; d_a = k uses the first k coordinates of the chain (nested sets). Every arm is matched
    to a cost of 10 s and must pass the full breadth rule. First chain with all four arms passing is taken."""
    for p in ["RE37", "RE41", "RE34", "RE35", "RE42"]:
        done = False
        for g in GS:
            for rot in range(4):
                chain = [(rot + i) % 4 for i in range(4)]
                arms, ok = [], True
                for k in (1, 2, 3, 4):
                    r = run(p, g, "bump", tuple(chain[:k]), None)
                    arms.append(r)
                    if not r.get("pass"):
                        ok = False
                        break
                save("C")
                if ok:
                    chosen.append(dict(problem=p, g=g, chain=chain, arms=arms))
                    save("C")
                    done = True
                    break
            if done:
                break
        if len(chosen) >= n:
            break


def block_D(n=2):
    """lifted versions. Order: RE37, RE41, RE61, RE34, RE35; g order as above; only breadth tasks with the bump a on (0, 1, 2).
    Arms: lift d = 10 and 20, each matched to a cost of 10 s and passing the full rule (best corner >= 3 s when exhaustive,
    >= 4 s when it is a search bound, as in notes/13)."""
    for p in ["RE37", "RE41", "RE61", "RE34", "RE35"]:
        for g in GS:
            base = FZ.get((p, g, "bump"))
            if base is None:
                continue
            arms, ok = [], True
            for ld in (10, 20):
                r = run(p, g, "bump", (0, 1, 2), ld, n=2**13)
                arms.append(r)
                if not r.get("pass"):
                    ok = False
                    break
            save("D")
            if ok:
                chosen.append(dict(problem=p, g=g, base=base, arms=arms))
                save("D")
                break
        if len(chosen) >= n:
            break


if __name__ == "__main__":
    b = sys.argv[1]
    {"B": block_B, "C": block_C, "D": block_D}[b]()
    save(b)
    print("CHOSEN", [(c["problem"], c["g"], c.get("chain")) for c in chosen])
