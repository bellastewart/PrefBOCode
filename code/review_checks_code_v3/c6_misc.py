"""Misc checks. usage: python c6_misc.py <snapshot copy>
(1) CRE24: size of the jump of U across the rounding step at the optimum; share of the feasible region within 1/2/5 s.
(2) Is the design in test_no_negative_regret_at_sobol_and_spread_starts feasible (otherwise the assertion is skipped)?
(3) Box optimum u_box (enters Delta): independent DE on U without constraints; max over infeasible designs of U_c.
(4) Number of TRUE-feasibility evaluations made by pbo_v2_beta1_feasoracle in one 60-comparison run (CRE24, seed 0).
(5) u_opt entries of the same true task under different human / margin keys."""
import sys, json, warnings
sys.path.insert(0, sys.argv[1]); warnings.filterwarnings("ignore")
import numpy as np, torch
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import get_optimum
torch.set_num_threads(1)
TASKS = {
 "CRE23": dict(problem="CRE23", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE31": dict(problem="CRE31", a="held_back", lam=4.0, constrained=True),
 "CRE32": dict(problem="CRE32", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE24": dict(problem="CRE24", a="bump", a_coords=(0,1,2,3), held_back=None, lam=2.0, constrained=True),
}
t = Task(TaskConfig(**TASKS["CRE24"])); s = t.s; o = get_optimum(t)
xb = torch.tensor([[1.0, 0.2, 1.5 / 11, 0.69913, 0.1, 1.0, 0.0]])
print("(1) CRE24 around my best point (u3 = 1.5/11 is the 18|19 teeth step):")
for du in (-1e-3, -1e-6, -1e-9, 0.0, 1e-9, 1e-6, 1e-3, 0.0909, 0.1636):
    x = xb.clone(); x[0, 2] += du
    print(f"    u3 = 1.5/11 {du:+.0e}: teeth {int(torch.round(17 + 11 * x[0, 2]))}, feasible {bool(t.feasible(x))}, regret vs cached {(o['u_opt'] - float(t.U(x))) / s:+.4f} s")
g = torch.Generator().manual_seed(5); X = torch.rand(2_000_000, 7, generator=g, dtype=torch.double)
with torch.no_grad():
    f = torch.cat([t.feasible(c) for c in X.split(100000)]); r = (o["u_opt"] - t.U(X[f])) / s
print(f"    feasible designs within 1 / 2 / 5 s of the optimum: {100*float((r<1).double().mean()):.3f} % / {100*float((r<2).double().mean()):.3f} % / {100*float((r<5).double().mean()):.2f} % of the feasible region ({int(f.sum())} feasible of 2e6); min regret in sample {float(r.min()):.2f} s")
x = torch.tensor([[0.9998, 0.1976, 0.1359, 0.7391, 0.9659, 0.999, 0.0005]])
print(f"(2) test design feasible: {bool(t.feasible(x))}; violation {float(t.violation(x)):.5f}; constraints > 0: {[(j, round(float(c), 5)) for j, c in enumerate(t.constraints(x)[0]) if c > 1e-6]}; regret if it were scored by U: {(o['u_opt'] - float(t.U(x))) / s:+.3f} s")
print("(3) box optimum and worst-case infeasible design:")
for name, kw in TASKS.items():
    tk = Task(TaskConfig(**kw)); d = tk.D; ob = get_optimum(tk); r_ = np.random.default_rng(3)
    NP = 400; P = r_.random((NP, d))
    def U(Z):
        with torch.no_grad(): return tk.U(torch.tensor(Z)).numpy()
    def Ucf(Z):
        with torch.no_grad():
            Zt = torch.tensor(Z); return torch.where(tk.feasible(Zt), torch.full((len(Zt),), -float("inf"), dtype=torch.double), tk.U_c(Zt)).numpy()
    res = []
    for fn in (U, Ucf):
        P = r_.random((NP, d)); u = fn(P)
        for _ in range(1500):
            a, b, c = (P[r_.permutation(NP)] for _ in range(3)); M = np.clip(a + 0.6 * (b - c), 0, 1); mk = r_.random((NP, d)) < 0.9
            T_ = np.where(mk, M, P); ut = fn(T_); better = ut >= u; P[better], u[better] = T_[better], ut[better]
        res.append(float(u.max()))
    print(f"    {name}: cached u_box {ob['u_box']:.6f}, DE u_box {res[0]:.6f} (cached is {'OK' if ob['u_box'] >= res[0] - 1e-7 else 'TOO LOW by %.3f s' % ((res[0]-ob['u_box'])/tk.s)}); gain {(ob['u_box']-ob['u_opt'])/tk.s:.3f} s; "
          f"Delta {tk.pen_delta/tk.s:.2f} s; max U_c over infeasible designs (DE) = u_opt - {(ob['u_opt'] - res[1])/tk.s:.3f} s (must be >= margin 5)")
print("(5) cached u_opt by key for the same true utility:")
C = json.load(open(sys.argv[1] + "/pmpbo/data/optima.json"))
for name, kw in TASKS.items():
    vals = {}
    for human, margin in (("penalised", 5.0), ("penalised", 20.0), ("u_only", 5.0)):
        k = TaskConfig(**kw, human=human, pen_margin=margin).key()
        if k in C: vals[f"{human}/m{margin:g}"] = C[k]["u_opt"]
    sp = (max(vals.values()) - min(vals.values())) / Task(TaskConfig(**kw)).s
    print(f"    {name}: {vals} spread {sp:.4f} s")
# (4)
from pmpbo.methods import MethodConfig, run
n = {"feasible": 0, "designs": 0}
orig = Task.feasible
def spy(self, X):
    n["feasible"] += 1; n["designs"] += int(np.prod(X.shape[:-1])); return orig(self, X)
Task.feasible = spy
import pmpbo.constraints as cmod
cmod_annot = cmod.annotate_log; cmod.annotate_log = lambda log, task, scorer: log
import pmpbo.methods as MM
for m in ("pbo_v2_beta1_feasoracle", "pbo_v2_beta1"):
    n.update(feasible=0, designs=0)
    L = REG = MM.REGISTRY[m](TaskConfig(**TASKS["CRE24"]), MethodConfig(name=m), 60, 0)
    print(f"(4) {m}: Task.feasible called {n['feasible']} times on {n['designs']} designs in one 60-comparison CRE24 run (scoring calls U_c, not feasible); final regret {L['final']['regret']/s:.2f} s")
