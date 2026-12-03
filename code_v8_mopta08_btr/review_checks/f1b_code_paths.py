"""F1 code-path coverage for the mean_module swap: which PairwiseGP paths honour the prior mean?
Each path is compared with the independent numpy Laplace solver at the model's own hyperparameters."""
import sys, copy, warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(4)
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP
from botorch.models.transforms import Normalize
from botorch.acquisition.preference import AnalyticExpectedUtilityOfBestOption
from gpytorch.means import Mean
sys.path.insert(0, "/global/u2/i/istewart/prefBO/code/review_checks"); sys.path.insert(0, "/global/u2/i/istewart/prefBO/code")
from f1_laplace_independent_lib import np_laplace, np_predict

class OffsetMean(Mean):
    def __init__(self, fn): super().__init__(); self.fn = fn
    def forward(self, x): return self.fn(x)
def a_true(x): return 2.0 * torch.exp(-8 * ((x[..., 0] - 0.3) ** 2 + (x[..., 1] - 0.6) ** 2))
def offset(x): return 2.0 * torch.sin(9 * x[..., 0]) * torch.cos(7 * x[..., 1]) + 3 * (x[..., 0] - x[..., 1]) ** 2
def make(seed, n_pts, n_cmp, off=offset, d=2):
    g = torch.Generator().manual_seed(seed)
    X = torch.rand(n_pts, d, dtype=torch.double, generator=g); U = off(X) + a_true(X)
    idx = torch.stack([torch.randperm(n_pts, generator=g)[:2] for _ in range(n_cmp)])
    win = torch.rand(n_cmp, dtype=torch.double, generator=g) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])
    return X, torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
def hyp(m): return m.covar_module.base_kernel.lengthscale.detach().numpy().ravel(), m.covar_module.outputscale.item()
def ref(X, comps, Xs, m, off=offset):
    ls, os_ = hyp(m); L = np_laplace(X.numpy(), comps.numpy(), off(X).numpy(), ls, os_)
    return np_predict(Xs.numpy(), X.numpy(), off(Xs).numpy(), L, ls, os_)
def swap(m, off=offset):
    m.mean_module = OffsetMean(off); m._x0 = None; m._update(m.transform_inputs(m.datapoints)); return m
np.random.seed(0); torch.manual_seed(0)
X, comps = make(21, 30, 60); Xs = torch.rand(25, 2, dtype=torch.double, generator=torch.Generator().manual_seed(7))

m = swap(PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())); m.eval()
rm, rv = ref(X, comps, Xs, m)
with torch.no_grad():
    p = m.posterior(Xs); print(f"1 posterior(q=25):            mean diff {np.abs(p.mean.squeeze(-1).numpy()-rm).max():.1e}  var diff {np.abs(p.variance.squeeze(-1).numpy()-rv).max():.1e}")
    pb = m.posterior(Xs.unsqueeze(1)); print(f"2 posterior(batch 25 x q=1):  mean diff {np.abs(pb.mean.flatten().numpy()-rm).max():.1e}  var diff {np.abs(pb.variance.flatten().numpy()-rv).max():.1e}")
    pt = m.posterior(X); L = np_laplace(X.numpy(), comps.numpy(), offset(X).numpy(), *hyp(m))
    print(f"3 posterior at training X:    mean vs numpy f_map diff {np.abs(pt.mean.squeeze(-1).numpy()-L['f']).max():.1e}")
# swap WITHOUT redoing the MAP (what happens if someone only assigns mean_module)
m_bad = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood()); m_bad.mean_module = OffsetMean(offset); m_bad.eval()
with torch.no_grad(): pbad = m_bad.posterior(Xs).mean.squeeze(-1).numpy()
print(f"4 swap without _update():     mean diff {np.abs(pbad-rm).max():.2f}  (stale zero-mean MAP mixed with new mean => WRONG unless _update is called)")
# deepcopy
mc = copy.deepcopy(m)
print(f"5 deepcopy: has data={not mc._has_no_data()} mean_module type={type(mc.mean_module).__name__}")
with torch.no_grad(): pc = mc.posterior(Xs)
print(f"   deepcopy posterior mean - offset(Xs): max abs = {np.abs(pc.mean.squeeze(-1).numpy()-offset(Xs).numpy()).max():.1e} (0 => prior only, data dropped); diff to true posterior {np.abs(pc.mean.squeeze(-1).numpy()-rm).max():.2f}")
# condition_on_observations (used by fantasize / look-ahead acquisition functions)
Xn = torch.rand(2, 2, dtype=torch.double, generator=torch.Generator().manual_seed(8)); cn = torch.tensor([[0, 1]])
mcond = m.condition_on_observations(Xn, cn); mcond.eval()
Xall = torch.cat([X, Xn]); call = torch.cat([comps, cn + 30])
rm2, rv2 = ref(Xall, call, Xs, mcond)
with torch.no_grad(): pc2 = mcond.posterior(Xs)
print(f"6 condition_on_observations:  n={mcond.n} m={mcond.m} mean diff {np.abs(pc2.mean.squeeze(-1).numpy()-rm2).max():.1e}  var diff {np.abs(pc2.variance.squeeze(-1).numpy()-rv2).max():.1e}")
# load_state_dict path
m2 = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood()); m2.mean_module = OffsetMean(offset)
sd = {k: v for k, v in m.state_dict().items()}; m2.covar_module.base_kernel.lengthscale = torch.tensor([[0.2, 0.6]], dtype=torch.double); sd2 = m2.state_dict()
m3 = swap(PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())); m3.load_state_dict(sd2); m3.eval()
rm3, rv3 = ref(X, comps, Xs, m3)
with torch.no_grad(): p3 = m3.posterior(Xs)
print(f"7 load_state_dict (ls->{hyp(m3)[0]}): mean diff {np.abs(p3.mean.squeeze(-1).numpy()-rm3).max():.1e}  var diff {np.abs(p3.variance.squeeze(-1).numpy()-rv3).max():.1e}")
# input transform: mean module receives TRANSFORMED inputs
Xraw = X * 10.0 - 5.0; bounds = torch.tensor([[-5.0, -5.0], [5.0, 5.0]], dtype=torch.double)
seen = {}
def off_raw(x): seen["min"], seen["max"] = x.min().item(), x.max().item(); return offset((x + 5.0) / 10.0)
mt = PairwiseGP(Xraw, comps, likelihood=PairwiseLogitLikelihood(), input_transform=Normalize(2, bounds=bounds)); swap(mt, off_raw); mt.eval()
with torch.no_grad(): ptm = mt.posterior(Xs * 10 - 5).mean.squeeze(-1).numpy()
print(f"8 with Normalize input_transform, offset written for RAW x: offset fn saw inputs in [{seen['min']:.2f},{seen['max']:.2f}] (raw range is [-5,5]); mean diff to reference {np.abs(ptm-rm).max():.2f}")
mt2 = PairwiseGP(Xraw, comps, likelihood=PairwiseLogitLikelihood(), input_transform=Normalize(2, bounds=bounds)); swap(mt2, offset); mt2.eval()
with torch.no_grad(): ptm2 = mt2.posterior(Xs * 10 - 5).mean.squeeze(-1).numpy()
print(f"   same, offset written for NORMALIZED x: mean diff to reference {np.abs(ptm2-rm).max():.1e}")
# prior-only model with swapped mean
mp = PairwiseGP(None, None, likelihood=PairwiseLogitLikelihood()); mp.mean_module = OffsetMean(offset); mp.eval()
with torch.no_grad(): pp = mp.posterior(Xs)
print(f"9 prior-only model: mean - offset max abs {np.abs(pp.mean.squeeze(-1).numpy()-offset(Xs).numpy()).max():.1e}")
# EUBO runs on the offset model
eubo = AnalyticExpectedUtilityOfBestOption(pref_model=m)
with torch.no_grad(): ev = eubo(torch.rand(5, 2, 2, dtype=torch.double))
print(f"10 AnalyticEUBO on offset model: finite={bool(torch.isfinite(ev).all())} values={np.round(ev.numpy(), 3).tolist()}")
# MAP convergence from the stock win-count init when the offset is large (fsolve maxfev=100, failure is silent)
print("11 MAP convergence vs numpy for large offsets, stock win-count init vs init at offset:")
for scale, n_pts, n_cmp in [(1, 100, 300), (10, 100, 300), (40, 100, 300), (40, 200, 400)]:
    off_s = (lambda x, s=scale: s * offset(x)); Xb, cb = make(31, n_pts, n_cmp, off_s)
    for init in ["wincount", "offset"]:
        mm = PairwiseGP(Xb, cb, likelihood=PairwiseLogitLikelihood()); mm.mean_module = OffsetMean(off_s)
        mm._x0 = None if init == "wincount" else off_s(Xb).numpy().copy(); mm._update(mm.datapoints)
        Lb = np_laplace(Xb.numpy(), cb.numpy(), off_s(Xb).numpy(), *hyp(mm))
        print(f"    offset x{scale:<3d} n={n_pts} m={n_cmp} init={init:8s}: max|f_map - numpy|={np.abs(mm.utility.detach().numpy()-Lb['f']).max():.2e} (sd of offset {off_s(Xb).std():.1f})")
# pmpbo implementation (read-only import): fit_pairwise + pairwise_mean vs numpy at its fitted hyperparameters
from pmpbo.models import fit_pairwise, pairwise_mean
mpm = fit_pairwise(X, comps, offset=offset)
ls, os_ = hyp(mpm); Lp = np_laplace(X.numpy(), comps.numpy(), offset(X).numpy(), ls, os_); rmp, rvp = np_predict(Xs.numpy(), X.numpy(), offset(Xs).numpy(), Lp, ls, os_)
with torch.no_grad(): pmm = pairwise_mean(mpm, Xs).numpy(); pv = mpm.posterior(Xs)
print(f"12 pmpbo.fit_pairwise(offset): fitted ls={np.round(ls,3)} os={os_:.3f}; pairwise_mean diff {np.abs(pmm-rmp).max():.1e}; posterior mean diff {np.abs(pv.mean.squeeze(-1).numpy()-rmp).max():.1e}; var diff {np.abs(pv.variance.squeeze(-1).numpy()-rvp).max():.1e}")
