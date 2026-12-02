"""Bug screen: ours_v2_beta1 on RE33 seed 16 asked the same 120 questions with the same answers at noise target 0.2 and 0.3.
Replay the simulated human (same uniform stream, read-only import of the frozen snapshot) and test whether that is possible without a bug:
a label can differ between the two noise levels only if the uniform draw falls between p(delta/s_0.2) and p(delta/s_0.3)."""
import sys, json, glob, numpy as np, torch
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521")
from pmpbo.task import Task, TaskConfig
from pmpbo.human import bt_prob
R = "/pscratch/sd/i/istewart/prefbo_runs/v2_E3_noise/"
logs = {}
for f in glob.glob(R + "RE33*ours_v2_beta1__b120__s16.json"):
    L = json.load(open(f)); logs[L["task"]["target_err"]] = L
out = []
for te in (0.2, 0.3):
    L = logs[te]; cfg = TaskConfig(**L["task"]); task = Task(cfg); rng = np.random.default_rng([16, 7919]); ok = 0; rows = []
    for q in [q for q in L["queries"] if q["type"] != "S"]:
        if q["type"] == "O": g = task.g(torch.tensor([q["y1"], q["y2"]], dtype=torch.double)); delta = float(g[0] - g[1])
        else: u = task.U(torch.tensor([q["x1"], q["x2"]], dtype=torch.double)); delta = float(u[0] - u[1])
        uni = rng.random(); lab = int(uni < bt_prob(delta, task.s)); ok += (lab == q["label"]); rows.append((delta, uni))
    out.append(rows); print(f"target {te}: s={task.s:.5f} (log {L['noise_scale_s']:.5f}); replayed labels equal logged labels in {ok}/{len(rows)}")
s2, s3 = logs[0.2]["noise_scale_s"], logs[0.3]["noise_scale_s"]
d = np.array(out[0]); p2 = np.array([bt_prob(x, s2) for x in d[:, 0]]); p3 = np.array([bt_prob(x, s3) for x in d[:, 0]])
print("draws falling between the two probabilities:", int(((d[:, 1] > np.minimum(p2, p3)) & (d[:, 1] < np.maximum(p2, p3))).sum()), "of", len(d))
print("a-priori probability that no label differs along this query sequence: %.3f" % np.prod(1 - np.abs(p2 - p3)), "; median |delta|/s(0.3) = %.2f" % np.median(np.abs(d[:, 0]) / s3))
