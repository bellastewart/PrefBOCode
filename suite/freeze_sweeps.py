#!/usr/bin/env python
"""Frozen arm list of the sweep blocks B-E (notes/18, part 2) from the sweep screening results. No method output is read.
Refuses to overwrite frozen_sweeps.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(HERE, "frozen_sweeps.json")
if os.path.exists(out):
    sys.exit(f"{out} exists: frozen, not overwritten")
import math
from screen import screen_one

OURS, SIMD, PBO, EUBO, BOPE = "ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_eubo", "bope"
OEX, SEX = "ours_v2_beta1_exacth", "sim_design_composite_v2_beta1_exacth"
KEEP = ("problem", "g", "a", "a_coords", "lift_d", "d", "m", "d_a", "lam", "s", "cost_s", "cost_min_s", "cost_max_s", "corner_s", "corner_exact", "sdU_s", "key", "short", "u_opt")
T = lambda r: {k: r.get(k) for k in KEEP}
fz = {(t["problem"], t["g"], t["a"]): t for t in json.load(open(os.path.join(HERE, "frozen_breadth.json")))["tasks"]}
rows = lambda b: json.load(open(os.path.join(HERE, "screening", f"rows_sweep{b}.json")))
blocks = []

# ---- B: lambda sweep. Arms {1/4, 1/2, 1, 2} x matched lambda (the x4 arm fails 2 <= sd(U)/s <= 30 on every candidate and was
# dropped before any method was run); first three candidates in the stated order whose four arms pass.
chains = []
for p, g in [("RE61", "chebyshev"), ("RE41", "chebyshev"), ("RE42", "target_then_min")]:
    arms = {r["mult"]: r for r in rows("B") if r["problem"] == p and r["g"] == g and r.get("mult") in (0.25, 0.5, 2.0)}
    assert len(arms) == 3 and all(r["sweep_pass"] for r in arms.values()), (p, g)
    base = dict(fz[(p, g, "bump")], corner_exact=True)
    al = [(-2, arms[0.25]), (-1, arms[0.5]), (0, base), (1, arms[2.0])]
    chains.append(dict(id=f"{p} {g} bump[0,1,2]", arms=[dict(x=x, task=T(r), out="suite_lam", methods=[OURS, SIMD, PBO, OEX, BOPE]) for x, r in al]))
blocks.append(dict(name="B_lambda", x_name="log2(λ / matched λ)", chains=chains, tests=[
    dict(id="B1", A=OURS, B=PBO, metric="AUC", predicted="positive"),
    dict(id="B2", A=OURS, B=BOPE, metric="Rfinal", predicted="negative")]))

# ---- C: d_a sweep at matched cost
chains = []
for c in json.load(open(os.path.join(HERE, "screening", "chosen_sweepC.json"))):
    assert all(r["pass"] for r in c["arms"])
    chains.append(dict(id=f"{c['problem']} {c['g']} bump chain {c['chain']}", arms=[dict(x=len(r["a_coords"]), task=T(r), out="suite_da", methods=[OURS, SIMD, PBO, OEX]) for r in c["arms"]]))
blocks.append(dict(name="C_da", x_name="d_a (number of coordinates of a)", chains=chains, tests=[
    dict(id="C1", A=OURS, metric="AUC", predicted="positive"),
    dict(id="C3", A=OURS, B=PBO, metric="AUC", predicted="positive")]))

# ---- D: lifted versions, N_S = 10 d arms in their own output directory
chains = []
for c in json.load(open(os.path.join(HERE, "screening", "chosen_sweepD.json"))):
    assert all(r["pass"] for r in c["arms"])
    base = dict(c["base"], corner_exact=True)
    arms = []
    for r in [base] + c["arms"]:
        x = math.log2(r["d"])
        arms.append(dict(x=x, task=T(r), out="suite_lift", methods=[OURS, SIMD, PBO, OEX, SEX, BOPE]))
        arms.append(dict(x=x, task=T(r), out="suite_lift_NS10d", methods=[OURS, SIMD], n_init_sim=10 * r["d"], n_init_sim_methods=[OURS, SIMD]))
    chains.append(dict(id=f"{c['problem']} {c['g']} bump[0,1,2] lifted", arms=arms))
blocks.append(dict(name="D_lift", x_name="log2(d)", chains=chains, tests=[
    dict(id="D1", A=PBO, B=OURS + "+NS", metric="AUC", predicted="positive"),
    dict(id="D2", A=OURS + "+NS", metric="AUC", predicted="positive (hypothesis predicts ~0; reported as an estimate against a 1 s margin)")]))

# ---- E: exploratory replication arm (restricted Thompson-sampling PBO of the BOPE paper)
chains = []
for p, g in [("RE41", "chebyshev"), ("RE42", "target_then_min"), ("RE61", "chebyshev"), ("RE35", "chebyshev")]:
    base = dict(fz[(p, g, "bump")], corner_exact=True)
    r0 = screen_one(p, g, "bump", (0, 1, 2), None, lam_fixed=0.0)
    print(p, g, "lambda=0: corner %.2f s, sd(U)/s %.1f, fails %s" % (r0["corner_s"], r0["sdU_s"], r0["fails"]), flush=True)
    chains.append(dict(id=f"{p} {g} bump[0,1,2]", arms=[
        dict(x=0, task=T(r0), out="suite_repl", methods=[OURS, PBO, EUBO, BOPE]),
        dict(x=0, task=T(r0), out="suite_repl", methods=["pbo_restricted_ts"], code="bopepbo"),
        dict(x=1, task=T(base), out="suite_repl", methods=["pbo_restricted_ts"], code="bopepbo")]))
blocks.append(dict(name="E_repl", x_name="0: λ = 0 (BOPE's setting); 1: matched λ (other methods' runs at the matched λ are the breadth runs, seeds 0-9)", chains=chains, tests=[]))
import datetime
json.dump({"frozen_at": datetime.datetime.now().isoformat(timespec="seconds"), "budget": 100, "seeds": 10, "blocks": blocks}, open(out, "w"), indent=1)
print("frozen ->", out)
