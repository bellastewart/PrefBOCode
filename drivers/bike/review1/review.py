"""Adversarial review of bike_f.pt. Compute node only."""
import sys, json, hashlib
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src")
import numpy as np, pandas as pd, torch
from bikebench.transformation import ordered_columns as oc, framed
from bikebench.design_evaluation import design_evaluation as de
from bikebench.data_loading import data_loading as dl
torch.manual_seed(1); rng = np.random.default_rng(777)
E = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
spec = json.load(open(f"{E}/bike_spec.json"))
print("sha ok", hashlib.sha256(open(f"{E}/bike_f.pt","rb").read()).hexdigest()==spec["sha256"]==open(f"{E}/SHA256.txt").read().split()[0])
print("SHA256.txt:", open(f"{E}/SHA256.txt").read())
M = torch.jit.load(f"{E}/bike_f.pt").eval()
cols = list(oc.bike_bench_columns); df = dl.load_bike_bench_train()
print("df shape", df.shape, "cols match", list(df.columns)==cols, "index dtype", df.index.dtype)
var = spec["variables"]; d = len(var)
# ---- Claim 2: variable set
cont = [c for c in cols if c not in oc.oh_bool_columns]
print("n cont", len(cont), "cont-not-in-var", [c for c in cont if c not in var])
print("var in oh/bool:", [v for v in var if v in oc.oh_bool_columns or 'OHCLASS' in v])
print("var dup", len(set(var))!=d, "first3", var[:3])
print("var_idx consistent", [cols.index(v) for v in var]==spec["var_idx_in_83"])
for v in var:
    x = df[v].values
    if np.all(x==np.round(x)): print("  integer-valued kept:", v, df[v].nunique())
# ---- reference bike
ref_lab = spec["ref_df_index"]
lab = type(df.index[0])(ref_lab) if not isinstance(df.index[0], str) else ref_lab
ref = df.loc[lab]; print("ref by label == ref by pos 2416:", np.array_equal(ref.values, df.iloc[2416].values),
      "spec full83 match:", np.allclose(ref.values, spec["ref_full83"], rtol=0, atol=0))
ref32 = ref.values.astype(np.float32)
EVS = [de.StructuralEvaluator(), de.UsabilityEvaluator(), de.FrameValidityEvaluator(), de.ValidationEvaluator()]
for e in EVS:
    if hasattr(e, "model"): e.model.eval()
fbb, names, isobj, _ = de.construct_tensor_evaluator(EVS, cols)
print("names == spec", names == spec["output_names"])
def full(Z):
    X = np.tile(ref32, (len(Z),1)); 
    for j,v in enumerate(var): X[:, cols.index(v)] = Z[:, j]
    return X
def bb(Z):
    with torch.no_grad(): return fbb(torch.tensor(full(Z))).numpy()
def mm(Z):
    with torch.no_grad(): return M(torch.tensor(Z, dtype=torch.float32)).numpy()
# my own quantiles
q01 = df[var].quantile(0.01).values; q99 = df[var].quantile(0.99).values; q50 = df[var].median().values
print("quantiles == spec", np.allclose(q01, spec["q01"]), np.allclose(q99, spec["q99"]))
lo_, hi_ = df[var].min().values, df[var].max().values
sets = {}
sets["box"] = (q01 + rng.uniform(size=(1500,d))*(q99-q01)).astype(np.float32)
sets["corners"] = np.where(rng.uniform(size=(500,d))<0.5, q01, q99).astype(np.float32)
sets["allq01_allq99_ref_q50"] = np.stack([q01,q99,ref[var].values,q50]).astype(np.float32)
oneax = []
for j in range(d):
    for v in (q01[j], q99[j], lo_[j], hi_[j]):
        z = ref[var].values.copy(); z[j] = v; oneax.append(z)
sets["one_axis_bounds_minmax"] = np.array(oneax, np.float32)
sets["minmax_box"] = (lo_ + rng.uniform(size=(500,d))*(hi_-lo_)).astype(np.float32)
for k,Z in sets.items():
    Yb, Ym = bb(Z), mm(Z)
    print(f"[{k}] n={len(Z)} nonidentical={(Yb!=Ym).sum()} maxabs={np.nanmax(np.abs(Yb-Ym)):.2e} nanM={np.isnan(Ym).sum()} nanB={np.isnan(Yb).sum()} infM={np.isinf(Ym).sum()}")
# Different BikeBench path: dataframe evaluator, and each evaluator separately
Z = sets["box"][:300]
dfZ = pd.DataFrame(full(Z), columns=cols)
dfe = de.construct_dataframe_evaluator(EVS); Rdf,_,_ = dfe(dfZ)
print("dataframe-path nonidentical", (Rdf.values != mm(Z)).sum(), "maxabs %.2e" % np.abs(Rdf.values-mm(Z)).max())
c=0; Ym = mm(Z)
for e in EVS:
    f1, n1, _, _ = de.construct_tensor_evaluator([e], cols)
    with torch.no_grad(): r = f1(torch.tensor(full(Z))).numpy()
    print("  separate", type(e).__name__, n1[:2], "nonident", (r != Ym[:, c:c+r.shape[1]]).sum(), "maxabs %.2e"%np.abs(r-Ym[:, c:c+r.shape[1]]).max()); c += r.shape[1]
# ---- usability: manual from raw model on (Saddle, Stack, CS)
ue = EVS[1]
with torch.no_grad():
    raw = ue.model(ue.preprocessor(torch.tensor(Z[:, :3]))).numpy().ravel()
print("usability = clip(1-raw): maxabs", np.abs(np.clip(1-raw,0,1)-Ym[:,6]).max())
# ---- Claim 2: RGB inert, and which variables are inert
base = sets["box"][:200].copy(); Yb0 = mm(base)
for j,v in enumerate(var):
    Zp = base.copy(); Zp[:, j] = q01[j] + rng.uniform(size=200)*(q99[j]-q01[j]); Yp = mm(Zp)
    ch = np.abs(Yp-Yb0).max(0)
    ch8 = ch[:8]; nch = int((ch>0).sum())
    if v.startswith("FIRST color") or ch8.max()==0 or j<3:
        print(f"  var {j} {v}: max change outputs0-7 {np.round(ch8,6).tolist()} n outputs changed {nch} {[names[i] for i in np.where(ch>0)[0]][:5]}")
# RGB at extreme values 0/255 and 256
Zp = base.copy(); Zp[:, 42:45] = 0; a = mm(Zp); Zp[:, 42:45] = 255; b = mm(Zp)
print("RGB 0 vs 255 outputs 0-7 nonident", (a[:,:8]!=b[:,:8]).sum(), "all", (a!=b).sum())
# ---- Claim 3: reference rule recompute
Xd = torch.tensor(df.values, dtype=torch.float32)
with torch.no_grad(): Yd = fbb(Xd).numpy()
Xv = df[var].values
ok = ((Yd[:,8:]<=0).all(1)) & (Yd[:,7]<=-0.25) & (Yd[:,4:6]<=-0.5).all(1) & ((Xv>=q01)&(Xv<=q99)).all(1)
dist = (((Xv-q50)/(q99-q01))**2).sum(1)
cand = np.where(ok)[0]; print("candidates", cand, df.index[cand].tolist(), "dist", dist[cand])
print("chosen pos", cand[np.argmin(dist[cand])], "label", df.index[cand[np.argmin(dist[cand])]])
# robustness: per-bike batch=1 eval of candidates and near-misses
near = np.where(((Yd[:,8:]<=0).all(1)) & (Yd[:,4:6]<=-0.45).all(1) & ((Xv>=q01)&(Xv<=q99)).all(1))[0]
for i in near:
    with torch.no_grad(): y1 = fbb(Xd[i:i+1]).numpy()[0]
    print("  near", i, df.index[i], "SFcon", Yd[i,4:6], "batch1", y1[4:6], "val", Yd[i,7], "dist %.3f"%dist[i])
print("ref SF:", 1-Yd[2416,4], 1-Yd[2416,5], "usab", Yd[2416,6], "mass", Yd[2416,0])
ux = pd.read_csv("/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src/resources/datasets/Predictive_Modeling_Datasets/usability_cont_X_train.csv", index_col=0)
uxt = pd.read_csv("/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src/resources/datasets/Predictive_Modeling_Datasets/usability_cont_X_test.csv", index_col=0)
print("ref label in usability train/test idx:", int(ref_lab) in ux.index, int(ref_lab) in uxt.index)
# is bike_bench.csv train only? overlap with structure test idx
sxt = pd.read_csv("/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src/resources/datasets/Predictive_Modeling_Datasets/structure_X_test.csv", index_col=0)
print("ref label in structure_X_test idx:", int(ref_lab) in sxt.index, "n bb idx in struct test", len(set(df.index.astype(int)) & set(sxt.index)))
# ---- Claim 4: usability label direction
for nm, X, Yf in [("train", ux, "usability_cont_Y_train.tab"), ("test", uxt, "usability_cont_Y_test.tab")]:
    Y = pd.read_csv("/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/repo/src/resources/datasets/Predictive_Modeling_Datasets/"+Yf, index_col=0, sep="\t")
    print(nm, "X cols", list(X.columns), "Y", list(Y.columns), "idx equal", (X.index==Y.index).all())
    with torch.no_grad(): p = ue.model(ue.preprocessor(torch.tensor(X.values, dtype=torch.float32))).numpy().ravel()
    y = Y.values.ravel()
    from scipy.stats import spearmanr
    print(f"  model raw vs average_rating: pearson {np.corrcoef(p,y)[0,1]:.3f} spearman {spearmanr(p,y)[0]:.3f} R2 {1-((p-y)**2).sum()/((y-y.mean())**2).sum():.3f}; y range {y.min():.2f}-{y.max():.2f} mean {y.mean():.2f}")
    # wrong order check
    with torch.no_grad(): p2 = ue.model(ue.preprocessor(torch.tensor(X[['Stack','Saddle height','CS textfield']].values, dtype=torch.float32))).numpy().ravel()
    print(f"  (if inputs permuted: R2 {1-((p2-y)**2).sum()/((y-y.mean())**2).sum():.3f})")
# clipping fraction
for k in ["box"]:
    u = mm(sets[k])[:,6]; print("usab clip frac box: at0", (u<=0).mean(), "at1", (u>=1).mean(), "quantiles", np.quantile(u,[0,.05,.5,.95,1]).round(3))
Zl = np.clip(ref[var].values + (rng.uniform(size=(2000,d))*2-1)*0.3*(q99-q01), q01, q99).astype(np.float32)
u = mm(Zl)[:,6]; print("usab clip frac ref+-0.3: at0", (u<=0).mean(), "at1", (u>=1).mean(), np.quantile(u,[0,.05,.5,.95,1]).round(3))
# usability only on 3 vars box
Z3 = np.tile(ref[var].values,(5000,1)).astype(np.float32); Z3[:,:3] = q01[:3]+rng.uniform(size=(5000,3))*(q99[:3]-q01[:3])
u = mm(Z3)[:,6]; print("usab clip frac 3-var box: at0", (u<=0).mean(), "at1", (u>=1).mean(), np.quantile(u,[0,.05,.5,.95,1]).round(3))
# usability training input range vs box
print("usab train X range", ux.min().values, ux.max().values, "box q01/q99 first3", q01[:3], q99[:3])
# ---- Claim 5: SF semantics vs structure test labels
se = EVS[0]
Xs, Ys = dl.load_structure_test_oh()
Xs = Xs[framed.FRAMED_ORDERED_COLUMNS].astype(float)
with torch.no_grad(): ps = se.model(se.preprocessor(torch.tensor(Xs.values, dtype=torch.float32))).numpy()
for j,c in enumerate(Ys.columns):
    y = Ys[c].values; p = ps[:, j]
    print(f"  struct {c}: R2 {1-((p-y)**2).sum()/((y-y.mean())**2).sum():.3f} median y {np.median(y):.3f} median p {np.median(p):.3f} slope {np.polyfit(y,p,1)[0]:.3f}")
print("label SF fail frac (planar,ecc) <1:", (Ys.iloc[:,4]<1).mean(), (Ys.iloc[:,5]<1).mean(), " <1.5:", (Ys.iloc[:,4]<1.5).mean(), (Ys.iloc[:,5]<1.5).mean())
print("bike_bench dataset model SF fail <1:", (Yd[:,4]>0).mean(), (Yd[:,5]>0).mean(), " <1.5:", (Yd[:,4]>-0.5).mean(), (Yd[:,5]>-0.5).mean())
# ---- Claim 6: batch dependence
Zb = sets["box"][:256]; Yref = mm(Zb)
outs = {}
for bs in (1, 2, 7, 64, 256):
    outs[bs] = np.concatenate([mm(Zb[i:i+bs]) for i in range(0, 256, bs)])
# same design in different batch companions
comp = np.concatenate([mm(np.concatenate([Zb[i:i+1], sets["box"][rng.integers(0,1500,31)]]))[:1] for i in range(256)])
outs["mixed"] = comp
sd = Yref.std(0); 
for k,v in outs.items():
    ad = np.abs(v-Yref)
    print(f"  batch {k}: nonident {(v!=Yref).sum()} max abs diff first8 {ad[:,:8].max(0)} ")
ad = np.max([np.abs(v-Yref) for v in outs.values()], 0)
print("  max batch diff / across-design std (outputs 0-7):", (ad[:,:8].max(0)/sd[:8]))
# geometric/feasibility flips due to batch
for k,v in outs.items():
    flip = ((v[:,4:]<=0) != (Yref[:,4:]<=0)).sum(); print("  feasibility sign flips", k, flip)
# small perturbation scale: output change for 1e-4 relative step in z
dz = Zb + (1e-4*(q99-q01)*rng.standard_normal(Zb.shape)).astype(np.float32)
print("  output change for 1e-4*range step (median abs, outputs0-7):", np.median(np.abs(mm(dz)-Yref)[:,:8],0))
print("  batch noise (median abs nonzero, outputs 0-7):", [float(np.median(np.abs(outs[1]-Yref)[:,j][np.abs(outs[1]-Yref)[:,j]>0])) if (outs[1]!=Yref)[:,j].any() else 0 for j in range(8)])
# repeat calls identical
print("  repeat-call identical:", np.array_equal(mm(Zb), mm(Zb)))
th = torch.get_num_threads(); torch.set_num_threads(1); Y1t = mm(Zb); torch.set_num_threads(th)
print("  threads 1 vs", th, "nonident", (Y1t!=Yref).sum(), "maxabs %.2e"%np.abs(Y1t-Yref).max())
# ---- Claim 7: dtype, grads
try:
    r = M(torch.tensor(Zb[:4], dtype=torch.float64)); print("float64 input accepted; out dtype", r.dtype, "equal to f32 path", np.array_equal(r.detach().numpy(), Yref[:4]))
except Exception as ex: print("float64 input ERROR:", type(ex).__name__, str(ex)[:200])
# float64 -> float32 cast rounding effect relative
z64 = (q01 + rng.uniform(size=(100,d))*(q99-q01))
print("  max rel cast error z:", np.max(np.abs(z64.astype(np.float32)-z64)/np.maximum(np.abs(z64),1e-9)))
# finite difference gradient check (float32, central differences, step = 1e-3 * range)
Zg = torch.tensor(Zl[:40], requires_grad=True)
J = torch.zeros(40, 8, d)
Y = M(Zg)
for o in range(8):
    g, = torch.autograd.grad(Y[:, o].sum(), Zg, retain_graph=True); J[:, o] = g
rngv = torch.tensor(q99-q01, dtype=torch.float32)
errs = []
for o in [0,1,2,3,4,5,6,7]:
    rel = []
    for j in range(d):
        h = 1e-3*rngv[j]
        zp = Zg.detach().clone(); zm = zp.clone(); zp[:, j] += h; zm[:, j] -= h
        with torch.no_grad(): fd = (M(zp)[:, o]-M(zm)[:, o])/(2*h)
        ad_ = J[:, o, j]
        rel.append(((fd-ad_).abs()*rngv[j]).numpy())   # error in units of output per unit-range
    rel = np.array(rel)  # d x 40
    scale = np.abs(J[:, o, :].numpy()*rngv.numpy()).max()
    print(f"  grad FD check out {o} {names[o]}: max|FD-AD|*range {rel.max():.3e}, median {np.median(rel):.3e}, scale max|AD|*range {scale:.3e}")
print("  grads finite", bool(torch.isfinite(J).all()))
print("DONE")
