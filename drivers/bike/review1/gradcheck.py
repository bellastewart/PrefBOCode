import json, numpy as np, torch
E = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
spec = json.load(open(f"{E}/bike_spec.json")); M = torch.jit.load(f"{E}/bike_f.pt").eval()
q01, q99 = np.array(spec["q01"]), np.array(spec["q99"]); ref = np.array(spec["ref_values"]); d = 48
rng = np.random.default_rng(5)
Z = np.clip(ref + (rng.uniform(size=(40, d))*2-1)*0.3*(q99-q01), q01, q99).astype(np.float32)
Zt = torch.tensor(Z, requires_grad=True); Y = M(Zt)
R = torch.tensor(q99-q01, dtype=torch.float32)
for o in range(7):
    g, = torch.autograd.grad(Y[:, o].sum(), Zt, retain_graph=True)
    out = []
    for s in (1e-2, 1e-3, 1e-4):
        bad = 0; tot = 0; maxrel = []
        for j in range(d):
            h = s*R[j]; zp = Zt.detach().clone(); zm = zp.clone(); zp[:, j] += h; zm[:, j] -= h
            with torch.no_grad(): fd = (M(zp)[:, o]-M(zm)[:, o])/(2*h)
            a = g[:, j]; err = (fd-a).abs(); tol = 0.02*a.abs() + 3e-6*(Y[:, o].detach().abs()+1)/h
            bad += int((err > tol).sum()); tot += 40
        out.append(f"step {s:g}: mismatch frac {bad/tot:.4f}")
    print(o, spec["output_names"][o], "; ".join(out))
# float64 path as the package does it: cast then grad
zd = torch.tensor(Z[:5].astype(np.float64), requires_grad=True); y = M(zd.float()); y[:, 6].sum().backward()
print("float64 cast path grad finite", bool(torch.isfinite(zd.grad).all()), zd.grad.dtype)
# usability gradient is zero for non-J vars?
print("usab grad nonzero outside first 3 vars:", bool((zd.grad[:, 3:] != 0).any()))
