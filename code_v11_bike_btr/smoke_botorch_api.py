"""Tiny smoke tests of the BoTorch APIs the paper needs (BoTorch 0.18.1). Each test is independent; prints PASS/FAIL."""
import inspect
import traceback
import warnings

warnings.filterwarnings("ignore")
import torch
from botorch.acquisition.logei import qLogNoisyExpectedImprovement
from botorch.acquisition.multi_objective.parego import qLogNParEGO
from botorch.acquisition.objective import GenericMCObjective, LearnedObjective
from botorch.acquisition.preference import AnalyticExpectedUtilityOfBestOption, qExpectedUtilityOfBestOption
from botorch.fit import fit_gpytorch_mll
from botorch.models import ModelListGP, SingleTaskGP
from botorch.models.deterministic import FixedSingleSampleModel
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood, PairwiseProbitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
from botorch.models.transforms import Normalize, Standardize
from botorch.optim import optimize_acqf
from botorch.utils.multi_objective.scalarization import get_chebyshev_scalarization
from gpytorch.mlls import ExactMarginalLogLikelihood, SumMarginalLogLikelihood

torch.manual_seed(0)
tk = dict(dtype=torch.double)
d, m, n = 4, 3, 12
X = torch.rand(n, d, **tk)
bounds = torch.stack([torch.zeros(d, **tk), torch.ones(d, **tk)])


def h(x):  # toy outcomes, m=3
    return torch.stack([x[..., 0] + x[..., 1], (x[..., 2] - 0.5) ** 2, torch.sin(3 * x[..., 3])], -1)


def g(y):  # toy utility on outcomes
    return y[..., 0] - 2 * y[..., 1] + 0.5 * y[..., 2]


def comps_from(util, n_cmp=15):
    idx = torch.stack([torch.randperm(len(util))[:2] for _ in range(n_cmp)])
    win = torch.rand(n_cmp, **tk) < torch.sigmoid(util[idx[:, 0]] - util[idx[:, 1]])
    return torch.where(win.unsqueeze(-1), idx, idx.flip(-1))


Y = h(X)
R = {}


def t_pairwise_probit():
    model = PairwiseGP(X, comps_from(g(Y)))
    assert isinstance(model.likelihood, PairwiseProbitLikelihood)
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(model.likelihood, model))
    p = model.posterior(torch.rand(5, d, **tk))
    return f"default likelihood={type(model.likelihood).__name__}; posterior mean {tuple(p.mean.shape)}"


def t_pairwise_logit():
    model = PairwiseGP(X, comps_from(g(Y)), likelihood=PairwiseLogitLikelihood())
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(model.likelihood, model))
    sig = inspect.signature(PairwiseGP.__init__)
    return f"logit OK; 'mean_module' in PairwiseGP.__init__ args: {'mean_module' in sig.parameters}; mean_module type: {type(model.mean_module).__name__}"


def _pref_model_on_outcomes():
    pm = PairwiseGP(Y, comps_from(g(Y)), likelihood=PairwiseLogitLikelihood(), input_transform=Normalize(d=m))
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(pm.likelihood, pm))
    return pm


def _outcome_model():
    om = SingleTaskGP(X, Y, input_transform=Normalize(d=d), outcome_transform=Standardize(m=m))
    fit_gpytorch_mll(ExactMarginalLogLikelihood(om.likelihood, om))
    return om


def t_analytic_eubo():
    pm = PairwiseGP(X, comps_from(g(Y)), likelihood=PairwiseLogitLikelihood())
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(pm.likelihood, pm))
    acq = AnalyticExpectedUtilityOfBestOption(pref_model=pm)
    cand, val = optimize_acqf(acq, bounds=bounds, q=2, num_restarts=2, raw_samples=32)
    return f"design-space EUBO pair {tuple(cand.shape)}, value {val.item():.3f}"


def t_qeubo():
    pm = PairwiseGP(X, comps_from(g(Y)), likelihood=PairwiseLogitLikelihood())
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(pm.likelihood, pm))
    acq = qExpectedUtilityOfBestOption(pref_model=pm)
    cand, val = optimize_acqf(acq, bounds=bounds, q=2, num_restarts=2, raw_samples=32)
    return f"qEUBO pair {tuple(cand.shape)}, value {val.item():.3f}"


def t_bope_pipeline():
    om, pm = _outcome_model(), _pref_model_on_outcomes()
    # PE stage: EUBO-zeta = analytic EUBO in outcome space through one posterior draw of the outcome model
    one_sample = FixedSingleSampleModel(model=om)
    acq = AnalyticExpectedUtilityOfBestOption(pref_model=pm, outcome_model=one_sample)
    cand, _ = optimize_acqf(acq, bounds=bounds, q=2, num_restarts=2, raw_samples=32)
    y_pair = one_sample(cand)  # the two (hypothetical) outcome vectors shown to the DM
    # experimentation stage: qLogNEI on the learned utility composed with the outcome model
    acq2 = qLogNoisyExpectedImprovement(model=om, X_baseline=X, objective=LearnedObjective(pref_model=pm), prune_baseline=True)
    c2, _ = optimize_acqf(acq2, bounds=bounds, q=1, num_restarts=2, raw_samples=32)
    return f"EUBO-zeta outcome pair {tuple(y_pair.shape)}; qLogNEI+LearnedObjective candidate {tuple(c2.shape)}"


def t_multi_output_gp():
    om = _outcome_model()
    ml = ModelListGP(*[SingleTaskGP(X, Y[:, j : j + 1], outcome_transform=Standardize(m=1)) for j in range(m)])
    fit_gpytorch_mll(SumMarginalLogLikelihood(ml.likelihood, ml))
    xt = torch.rand(5, d, **tk)
    return f"SingleTaskGP(m=3) mean {tuple(om.posterior(xt).mean.shape)}; ModelListGP mean {tuple(ml.posterior(xt).mean.shape)}"


def t_parego():
    om = _outcome_model()
    acq = qLogNParEGO(model=om, X_baseline=X)
    c, _ = optimize_acqf(acq, bounds=bounds, q=1, num_restarts=2, raw_samples=32)
    # fixed-weight variant (the paper's 'MOBO with fixed weights' baseline)
    w = torch.tensor([0.5, 0.3, 0.2], **tk)
    scal = get_chebyshev_scalarization(weights=w, Y=Y)
    acq2 = qLogNoisyExpectedImprovement(model=om, X_baseline=X, objective=GenericMCObjective(lambda s, X=None: scal(s)))
    c2, _ = optimize_acqf(acq2, bounds=bounds, q=1, num_restarts=2, raw_samples=32)
    import botorch.acquisition.multi_objective as mo
    return f"qLogNParEGO cand {tuple(c.shape)}; fixed-weight Chebyshev+qLogNEI cand {tuple(c2.shape)}; classic 'qNParEGO' class exported: {hasattr(mo, 'qNParEGO')}"


for name, fn in list(globals().items()):
    if name.startswith("t_"):
        try:
            print(f"PASS {name[2:]}: {fn()}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {name[2:]}: {type(e).__name__}: {e}", flush=True)
            traceback.print_exc()
