"""BIKE step 1 (bikebench env, compute node only): choose the reference bike and variable list by fixed rules,
export a TorchScript module f(z) -> 39 outputs, verify it against BikeBench's own evaluator.

Rules (fixed before any method result exists):
  Variables: the 52 continuous BikeBench parameters minus the 4 count parameters (integer-valued, < 30 distinct
             values: cogs, chainrings, front/rear spoke counts) -> d = 48. Order: Saddle height, Stack, CS textfield, then the rest in
             bike_bench_columns order.
  Reference bike: among bike_bench TRAIN bikes that
             (i) pass all 31 geometric checks (all <= 0),
             (ii) validity-model output <= -0.25 (predicted invalid probability <= 0.25),
             (iii) both safety-factor constraint values <= -0.5 (SF >= 1.5, the BikeBench paper's threshold),
             (iv) every chosen variable inside [q01, q99] (closed; first attempt with the open interval gave 0 candidates),
             pick the bike minimising sum_j ((x_j - median_j) / (q99_j - q01_j))^2 over chosen variables
             (most typical bike). Fallback if (i)-(iv) is empty, in this order: (val<=-0.25, SF>=1.25), (val<=0, SF>=1.25), (val<=0, SF>=1.1).
Outputs (columns of f): 0 mass, 1 planar compliance, 2 transverse compliance, 3 eccentric compliance,
  4 planar SF constraint (1 - SF), 5 eccentric SF constraint (1 - SF), 6 usability score (lower = more usable),
  7 validity-model output (pred - 0.5, <= 0 valid), 8..38 the 31 geometric checks (<= 0 valid).
Input: z float32 (n, d) in physical units (BikeBench units, mm / deg).
"""
import sys, json, hashlib, os
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src")
import numpy as np, pandas as pd, torch
from bikebench.transformation import ordered_columns as oc
from bikebench.design_evaluation import design_evaluation as de
from bikebench.data_loading import data_loading as dl

OUT = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
os.makedirs(OUT, exist_ok=True)
torch.manual_seed(0); rng = np.random.default_rng(12345)
print("torch", torch.__version__, "threads", torch.get_num_threads())

cols = list(oc.bike_bench_columns)
df = dl.load_bike_bench_train()
assert list(df.columns) == cols
cont = [c for c in cols if c not in oc.oh_bool_columns]
assert len(cont) == 52, len(cont)
# count-type parameters: integer-valued with < 30 distinct values (the feasibility check's definition; cogs,
# chainrings, spoke counts). RGB colours and Seatpost LENGTH are integer-valued in the data but are continuous
# quantities in BikeBench (RGB are inert for every output used here) and are kept.
intlike = [c for c in cont if np.all(df[c].values == np.round(df[c].values)) and df[c].nunique() < 30]
print("integer-valued count parameters (excluded):", intlike)
assert len(intlike) == 4
first = list(oc.USABILITY_COLUMNS)  # ['Saddle height', 'Stack', 'CS textfield']
assert first == ["Saddle height", "Stack", "CS textfield"]
var = first + [c for c in cont if c not in intlike and c not in first]
d = len(var); print("d =", d); print("variables:", var)
q = df[var].quantile([0.01, 0.5, 0.99])
q01, q50, q99 = q.loc[0.01].values, q.loc[0.5].values, q.loc[0.99].values
assert np.all(q99 > q01)

# ---- BikeBench evaluators (one combined evaluator, BikeBench's own construction)
EVS = [de.StructuralEvaluator(), de.UsabilityEvaluator(), de.FrameValidityEvaluator(), de.ValidationEvaluator()]
for e in EVS:
    if hasattr(e, "model"):
        e.model.eval()
        for p in e.model.parameters(): p.requires_grad_(False)
f_bb, names, _, _ = de.construct_tensor_evaluator(EVS, cols)
assert len(names) == 39, len(names)
print("output names:", names)

Xd = torch.tensor(df.values, dtype=torch.float32)
with torch.no_grad(): Yd = f_bb(Xd).numpy()
geom_ok = (Yd[:, 8:] <= 0).all(1); val = Yd[:, 7]; sf = Yd[:, 4:6]
Xv = df[var].values
inside = ((Xv >= q01) & (Xv <= q99)).all(1)
dist = (((Xv - q50) / (q99 - q01)) ** 2).sum(1)
print("dataset: geom pass %d, +val<=0 %d, +SF>=1 %d" % (geom_ok.sum(), (geom_ok & (val <= 0)).sum(),
      (geom_ok & (val <= 0) & (sf <= 0).all(1)).sum()))
ref_idx, rule_used = None, None
for nm, m_ in [("geom", geom_ok), ("inside", inside), ("geom&val<=-.25", geom_ok & (val <= -0.25)),
               ("geom&SF>=1.5", geom_ok & (sf <= -0.5).all(1)), ("geom&SF>=1.25", geom_ok & (sf <= -0.25).all(1)),
               ("geom&SF>=1.1", geom_ok & (sf <= -0.1).all(1)), ("geom&SF>=1.25&inside", geom_ok & (sf <= -0.25).all(1) & inside)]:
    print("count", nm, int(m_.sum()))
for vthr, sthr in [(-0.25, -0.5), (-0.25, -0.25), (0.0, -0.25), (0.0, -0.1)]:
    ok = geom_ok & (val <= vthr) & (sf <= sthr).all(1) & inside
    print(f"candidates (val<={vthr}, SFcon<={sthr}, inside): {ok.sum()}")
    if ok.sum() > 0:
        cand = np.where(ok)[0]; ref_idx = int(cand[np.argmin(dist[cand])]); rule_used = (vthr, sthr); break
assert ref_idx is not None
ref_row = df.iloc[ref_idx]
print("REFERENCE bike: positional index", ref_idx, "df index label", df.index[ref_idx], "rule", rule_used,
      "dist", dist[ref_idx])
print("reference outputs:", dict(zip(names[:8], Yd[ref_idx, :8].round(5).tolist())))
ref83 = torch.tensor(ref_row.values.astype(np.float32))
var_idx = [cols.index(c) for c in var]


class BikeF(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.register_buffer("ref", ref83.clone())
        self.register_buffer("vidx", torch.tensor(var_idx, dtype=torch.long))
        # registered so trace stores weights as module parameters (not required for correctness)
        self.m_struct, self.m_usab, self.m_valid = EVS[0].model, EVS[1].model, EVS[2].model

    def forward(self, z):
        X = self.ref.unsqueeze(0).repeat(z.shape[0], 1)
        X = X.index_copy(1, self.vidx, z)
        return f_bb(X)


mod = BikeF().eval()
ex = torch.tensor(q50, dtype=torch.float32).unsqueeze(0).repeat(5, 1) + torch.randn(5, d) * 0.01
checks = [(torch.tensor(q01 + rng.uniform(size=(n, d)) * (q99 - q01), dtype=torch.float32),) for n in (1, 3, 64)]
# check_trace=False: the built-in graph comparison flags only mangled class names / value numbering
# (step1 attempt 2 log); correctness is checked numerically below at batch sizes 1, 3, 64, 1000, 4096.
traced = torch.jit.trace(mod, (ex,), check_trace=False)
path = os.path.join(OUT, "bike_f.pt")
traced.save(path)
sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
print("saved", path, "sha256", sha)
loaded = torch.jit.load(path)


# ---- verification: independent construction of the 83-vector with numpy (not the wrapper's index_copy)
def full83(Z):
    X = np.tile(ref_row.values.astype(np.float32), (len(Z), 1))
    X[:, var_idx] = Z
    return torch.tensor(X)

def cmp(A, B, tag):
    A, B = np.asarray(A, np.float64), np.asarray(B, np.float64)
    ad = np.abs(A - B); rel = ad / np.maximum(np.abs(B), 1e-6)
    nonid = int((A != B).sum())
    print(f"[{tag}] n={len(A)} max|diff|={ad.max():.3e} max rel(denom max(|ref|,1e-6))={rel.max():.3e} "
          f"non-identical entries={nonid} / {A.size}")
    return float(ad.max()), float(rel.max()), nonid

res = {}
Z1 = (q01 + rng.uniform(size=(1000, d)) * (q99 - q01)).astype(np.float32)  # full q01..q99 box
Z2 = np.clip(ref_row[var].values + (rng.uniform(size=(1000, d)) * 2 - 1) * 0.3 * (q99 - q01), q01, q99).astype(np.float32)
for tag, Z in [("q01q99_box", Z1), ("ref_pm0.3", Z2)]:
    with torch.no_grad():
        Yb = f_bb(full83(Z)).numpy()
        Yt = loaded(torch.tensor(Z)).numpy()
    res[tag] = cmp(Yt, Yb, tag + " traced-vs-bikebench")
    # batch-size independence of the traced module
    with torch.no_grad():
        Y1 = np.concatenate([loaded(torch.tensor(Z[i:i + 1])).numpy() for i in range(50)])
    cmp(Y1, Yb[:50], tag + " traced batch=1 vs bikebench")
    print(tag, "frac geom pass %.3f, frac val<=0 %.3f, frac SF ok %.3f" % ((Yb[:, 8:] <= 0).all(1).mean(),
          (Yb[:, 7] <= 0).mean(), (Yb[:, 4:6] <= 0).all(1).mean()))
    np.savez(os.path.join(OUT, f"verify_{tag}.npz"), Z=Z, Y_bikebench=Yb, Y_traced=Yt)

# batch-size independence at several sizes, fresh draws
for n in (1, 3, 64, 4096):
    Z = (q01 + rng.uniform(size=(n, d)) * (q99 - q01)).astype(np.float32)
    with torch.no_grad(): cmp(loaded(torch.tensor(Z)).numpy(), f_bb(full83(Z)).numpy(), f"batch {n} traced-vs-bikebench")

# gradients (the package optimiser differentiates h): traced vs original pipeline
Zg = torch.tensor(Z2[:200], requires_grad=True)
W = torch.tensor(rng.normal(size=(200, 7)), dtype=torch.float32)
(loaded(Zg)[:, :7] * W).sum().backward(); g_t = Zg.grad.clone(); Zg.grad = None
Zg2 = torch.tensor(Z2[:200], requires_grad=True)
X = ref83.unsqueeze(0).repeat(200, 1).index_copy(1, torch.tensor(var_idx), Zg2)
(f_bb(X)[:, :7] * W).sum().backward()
cmp(g_t.numpy(), Zg2.grad.numpy(), "gradient traced-vs-bikebench (outputs 0..6)")

# ---- reference-bike check through the traced module
with torch.no_grad():
    yr = loaded(torch.tensor(ref_row[var].values.astype(np.float32)).unsqueeze(0)).numpy()[0]
cmp(yr[None], Yd[ref_idx][None], "reference bike traced-vs-dataset-eval")

spec = dict(created="2026-12-02", bikebench_commit="0198754f1c157778519461eed92f6dbd25f1fb1b",
            torch_export=torch.__version__, sha256=sha, file=path, d=d, variables=var, var_idx_in_83=var_idx,
            excluded_integer_valued=intlike, q01=q01.tolist(), q50=q50.tolist(), q99=q99.tolist(),
            ref_positional_index=ref_idx, ref_df_index=str(df.index[ref_idx]), ref_rule=list(rule_used),
            ref_values=ref_row[var].values.astype(float).tolist(), ref_full83=ref_row.values.astype(float).tolist(),
            ref_outputs=Yd[ref_idx].astype(float).tolist(), output_names=names, columns83=cols,
            verify=res, input_dtype="float32")
json.dump(spec, open(os.path.join(OUT, "bike_spec.json"), "w"), indent=1)
print("wrote bike_spec.json")
