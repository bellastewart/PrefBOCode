"""Adversarial check of F4 (BOCoDe counts, sign convention, RE91/RE36/CRE25, d/m/constraints) and F5 (qNParEGO)."""
import warnings; warnings.filterwarnings("ignore")
import collections, math, numpy as np, torch
import bocode
torch.set_num_threads(2)
print("bocode", bocode.__version__ if hasattr(bocode, "__version__") else "?")
metas = list(bocode.list_metadata())
print("registered names via list_metadata:", len(metas), " unique:", len({m["name"] for m in metas}))
try: print("list_problems() count:", len(bocode.list_problems()))
except Exception as e: print("list_problems() failed", e)
print("application counts:", dict(collections.Counter(str(m.get("application")) for m in metas)))
def cnt(pred): return sum(1 for m in metas if pred(m))
for apps in [("Engineering",), ("Engineering", "EngiBench")]:
    E = [m for m in metas if str(m.get("application")) in apps]
    print(f"apps={apps}: total={len(E)}  _PS-named={sum(m['name'].endswith('_PS') for m in E)}  m>=2: {sum((m.get('num_objectives') or 0)>=2 for m in E)}  "
          f"m>=3: {sum((m.get('num_objectives') or 0)>=3 for m in E)}  constrained(num_constraints>0): {sum((m.get('num_constraints') or 0)>0 for m in E)}  "
          f"m>=2 or constrained: {sum((m.get('num_objectives') or 0)>=2 or (m.get('num_constraints') or 0)>0 for m in E)}")
for kw in [dict(application="Engineering"), dict(application="Engineering", constrained=True), dict(application="EngiBench")]:
    try: print("list_problems", kw, "->", len(bocode.list_problems(**kw)))
    except Exception as e: print("list_problems", kw, "failed:", str(e)[:100])
tr = [m for m in metas if "truss" in m["name"].lower()]
print("truss-named problems:", [(m["name"], m.get("dim"), m.get("num_objectives"), m.get("num_constraints")) for m in tr])

print("\n-- d / m / constraints: metadata vs instantiated problem vs evaluate() output shape")
for name in ["RE37", "RE32", "RE33", "RE34", "RE41", "CRE31", "CTS1", "Truss72D_SingleForce", "RE21", "RE36", "RE91", "CRE25"]:
    md = bocode.get_metadata(name)
    try:
        p = bocode.get_problem(name)(); b = p.torch_bounds.to(torch.double)
        x = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(2, p.dim, dtype=torch.double, generator=torch.Generator().manual_seed(5))
        v, c = p.evaluate(x)
        print(f"  {name:22s} meta(d,m,k)=({md.get('dim')},{md.get('num_objectives')},{md.get('num_constraints')}) inst=({p.dim},{p.num_objectives},{p.num_constraints}) "
              f"out obj{tuple(v.shape)} {v.dtype} con{tuple(c.shape)}")
    except Exception as e:
        print(f"  {name}: FAILED {type(e).__name__}: {str(e)[:150]}")

print("\n-- sign convention: RE21 closed form (Tanabe & Ishibuchi 2020, minimization): f1=L(2x1+sqrt2 x2+sqrt(x3)+x4), f2=(F L/E)(2/x1+2sqrt2/x2-2sqrt2/x3+2/x4), F=10,E=2e5,L=200")
p = bocode.get_problem("RE21")(); b = p.torch_bounds.to(torch.double)
x = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(3, 4, dtype=torch.double, generator=torch.Generator().manual_seed(1))
v, c = p.evaluate(x); xn = x.numpy(); s2 = math.sqrt(2)
f1 = 200 * (2 * xn[:, 0] + s2 * xn[:, 1] + np.sqrt(xn[:, 2]) + xn[:, 3]); f2 = (10 * 200 / 2e5) * (2 / xn[:, 0] + 2 * s2 / xn[:, 1] - 2 * s2 / xn[:, 2] + 2 / xn[:, 3])
print("  bounds:", b.tolist()); print("  bocode:", v.tolist()); print("  my formula (min frame):", np.stack([f1, f2], 1).tolist())
print("  max |bocode + formula| (0 => exactly negated):", np.abs(v.numpy() + np.stack([f1, f2], 1)).max(), " relative:", (np.abs(v.numpy() + np.stack([f1, f2], 1)) / np.abs(np.stack([f1, f2], 1))).max())
p = bocode.get_problem("RE37")(); v, _ = p.evaluate(torch.zeros(1, 4, dtype=torch.double))
print("  RE37 at x=0 (paper constants f=(0.692,0.153,0.370) in minimization):", v.tolist())
v1, _ = p.evaluate(torch.tensor([[1.0, 0, 0, 0]], dtype=torch.double)); print("  RE37 at x=(1,0,0,0): expect min-frame f1=0.692+0.477-0.167=1.002 ->", v1.tolist())

print("\n-- RE91 determinism: same x twice (and other problems as control)")
for name in ["RE91", "RE37", "RE41", "CRE31", "CTS1", "Truss72D_SingleForce"]:
    p = bocode.get_problem(name)(); b = p.torch_bounds.to(torch.double)
    x = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(1, p.dim, dtype=torch.double, generator=torch.Generator().manual_seed(2))
    if hasattr(p, "enforce_variable_types"): x = p.enforce_variable_types(x)
    v1, c1 = p.evaluate(x); v2, c2 = p.evaluate(x)
    d = (v1 - v2).abs().flatten()
    print(f"  {name:22s} max|obj diff| between two calls = {d.max().item():.3e}; objectives differing: {(d>0).sum().item()}/{d.numel()}" + (f"  per-obj {np.round(d.numpy(),4).tolist()}" if name == "RE91" else ""))
torch.manual_seed(0); p = bocode.get_problem("RE91")(); a1, _ = p.evaluate(x0 := torch.tensor([[1.0, 0.9, 1.0, 1.0, 1.75, 0.8, 0.8]], dtype=torch.double)); torch.manual_seed(0); a2, _ = p.evaluate(x0)
print("  RE91 with torch.manual_seed(0) before each call: max diff", (a1 - a2).abs().max().item(), "(0 => noise comes from torch global RNG)")

print("\n-- piecewise constancy probes: perturb each coordinate; fraction of 200 random base points whose objectives are unchanged")
for name in ["RE36", "CRE25", "RE37", "RE35", "RE22"]:
    p = bocode.get_problem(name)(); b = p.torch_bounds.to(torch.double); g = torch.Generator().manual_seed(3)
    x = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(200, p.dim, dtype=torch.double, generator=g)
    v0, c0 = p.evaluate(x); out = []
    for rel in [1e-3, 2e-2]:
        fr = []
        for j in range(p.dim):
            xp = x.clone(); xp[:, j] = torch.minimum(xp[:, j] + rel * (b[j, 1] - b[j, 0]), b[j, 1])
            v1, c1 = p.evaluate(xp)
            same = ((v1 - v0).abs().amax(1) == 0) & (((c1 - c0).abs().amax(1) == 0) if c0.numel() else True)
            fr.append(round(same.double().mean().item(), 3))
        out.append((rel, fr))
    xr = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(5000, p.dim, dtype=torch.double, generator=g); vr, _ = p.evaluate(xr)
    print(f"  {name:6s} unchanged fraction per dim: step 0.1% of range {out[0][1]}; step 2% of range {out[1][1]}; distinct values of objective 2 among 5000 random points: {len(torch.unique(vr[:, 1]))}")

print("\n-- F5: qNParEGO names in botorch")
import botorch, importlib, pkgutil
print("botorch", botorch.__version__)
hits = []
for mi in pkgutil.walk_packages(botorch.__path__, "botorch."):
    if ".test" in mi.name: continue
    try: mod = importlib.import_module(mi.name)
    except Exception: continue
    for n in dir(mod):
        if "parego" in n.lower(): hits.append((n, getattr(getattr(mod, n), "__module__", mi.name)))
print("  names containing 'parego':", sorted(set(hits)))
for path in ["botorch.acquisition.multi_objective.parego.qLogNParEGO", "botorch.acquisition.multi_objective.parego.qNParEGO",
             "botorch.acquisition.multi_objective.qNParEGO", "botorch.acquisition.qNParEGO", "botorch.acquisition.multi_objective.qLogNParEGO"]:
    mod, n = path.rsplit(".", 1)
    try: print(f"  {path}: {'EXISTS' if hasattr(importlib.import_module(mod), n) else 'missing'}")
    except Exception as e: print(f"  {path}: import error {e}")
