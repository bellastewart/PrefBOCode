"""v16 review experiments on the five test problems at d=50 (settings copied from the published v5_heldout_knownS runs).
3a: simulator-informed PBO (sipbo_v3, sipbo_v3_knownS), default noise.
3b: per-query noise. O-clean (s_mult_O 0.5, 0.25): only methods that ask outcome comparisons change (ours_v3, ours_v3_knownS).
    D-noisy (s_mult_D 2): all eight simulator / preference methods.
Repro gate: ours_v3_knownS, sim_design_composite_v3_knownS, pbo_v3_knownS seed 0 must equal v5_heldout_knownS exactly."""
import glob, json
R = "/pscratch/sd/i/istewart/prefbo_runs"; OUT = f"{R}/v16_review"
cl = {}
for f in glob.glob(f"{R}/v5_heldout_knownS/*L50*__ours_v3_knownS__b100__s0.json"):
    c = json.load(open(f))["cli"]
    cl[c["problem"]] = (f"--problem {c['problem']} --g {c['g']} --a {c['a']} --a-coords {' '.join(map(str, c['a_coords']))} "
                        f"--lam {c['lam']:g} --lift-d {c['lift_d']} --target-err {c['target_err']} --budget {c['budget']} "
                        f"--sim-every {c['sim_every']} --checkpoint-every {c['checkpoint_every']}")
assert sorted(cl) == ["RE34", "RE35", "RE41", "RE42", "RE61"], sorted(cl)
heavy, light = [], []
def add(m, extra, out, seeds=range(10)):
    for p, t in sorted(cl.items()):
        for s in seeds:
            line = f"{t} {extra} --method {m} --seed {s} --out {OUT}/{out}".replace("  ", " ")
            (light if m.startswith("pbo") else heavy).append(line)
for m in ("ours_v3_knownS", "sim_design_composite_v3_knownS", "pbo_v3_knownS"):
    add(m, "", "repro", seeds=[0])
for m in ("sipbo_v3", "sipbo_v3_knownS"):
    add(m, "", "sipbo")
for k in ("0.5", "0.25"):
    for m in ("ours_v3", "ours_v3_knownS"):
        add(m, f"--s-mult-O {k}", f"Oclean{k}")
for m in ("ours_v3", "ours_v3_knownS", "sim_design_composite_v3", "sim_design_composite_v3_knownS", "pbo_v3", "pbo_v3_knownS", "sipbo_v3", "sipbo_v3_knownS"):
    add(m, "--s-mult-D 2", "Dnoisy2")
open(f"{R}/drivers/review16/R16.tasks", "w").write("\n".join(heavy + light) + "\n")  # long runs first
print(len(heavy), "heavy +", len(light), "light =", len(heavy) + len(light))
