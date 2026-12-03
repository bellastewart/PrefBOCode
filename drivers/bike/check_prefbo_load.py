"""BIKE step 1b (prefbo env, compute node): load the exported TorchScript module WITHOUT bikebench and compare with
the outputs BikeBench produced in its own env (verify_*.npz). Also checks float64-input path used by the package."""
import json, hashlib, sys
import numpy as np, torch
D = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
spec = json.load(open(f"{D}/bike_spec.json"))
sha = hashlib.sha256(open(spec["file"], "rb").read()).hexdigest()
print("torch", torch.__version__, "sha256", sha, "matches spec:", sha == spec["sha256"])
assert "bikebench" not in sys.modules
m = torch.jit.load(spec["file"])
assert not any(k.startswith("bikebench") for k in sys.modules), "bikebench got imported"
for tag in ["q01q99_box", "ref_pm0.3"]:
    z = np.load(f"{D}/verify_{tag}.npz")
    with torch.no_grad():
        Y = m(torch.tensor(z["Z"])).numpy()
        Y1 = np.concatenate([m(torch.tensor(z["Z"][i:i + 1])).numpy() for i in range(50)])
    for ref_name in ["Y_bikebench", "Y_traced"]:
        R = z[ref_name].astype(np.float64); ad = np.abs(Y - R)
        print(f"[{tag}] prefbo-load vs {ref_name}: max|diff| {ad.max():.3e} max rel {(ad / np.maximum(np.abs(R), 1e-6)).max():.3e}"
              f" non-identical {(Y != z[ref_name]).sum()} / {Y.size}")
    print(f"[{tag}] batch=1 vs bikebench non-identical {(Y1 != z['Y_bikebench'][:50]).sum()}")
# float64 path: package casts x (double) -> float32 before calling; gradient flows through the cast
zd = torch.tensor(np.load(f"{D}/verify_ref_pm0.3.npz")["Z"][:20], dtype=torch.double, requires_grad=True)
out = m(zd.float()).double()
out[:, :7].sum().backward()
print("float64 path: finite grads", bool(torch.isfinite(zd.grad).all()), "grad shape", tuple(zd.grad.shape))
print("reference outputs reproduced:", np.allclose(m(torch.tensor([spec["ref_values"]], dtype=torch.float32)).detach().numpy()[0],
                                                    np.array(spec["ref_outputs"], dtype=np.float32), rtol=0, atol=0))
