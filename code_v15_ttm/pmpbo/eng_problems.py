"""Engineering problems added for the BOPE / high-d block (notes/33). Task-side only: no method reads this module.

Every class exposes the interface of ``problems.BocodeProblem`` that Task / scoring use:
``name, d, lb, ub, m_total, out_lo, out_hi, raw(x01), outcomes(x01), differentiable``.

1. ``BOPE_VS`` — vehicle safety (crashworthiness; Liao et al. 2008, = BoTorch ``VehicleSafety`` = BOCoDe
   ``VehicleSafety`` / ``RE34``), d = 5, m = 3, in BOPE's OWN normalisation (preference-exploration repo,
   test_functions.NegativeVehicleSafety): f = -F(x), then (f - lo) / (hi - lo) with BOPE's fixed bounds. ``outcomes``
   returns that vector unchanged (no percentile renormalisation), because BOPE's utility parameters (thresholds 0.5 / 0.8)
   refer to it.
2. ``BOPE_CC`` — car cab design (Deb & Jain 2014; RE9-7-1 of Tanabe & Ishibuchi 2020), d = 7, m = 9, BOPE's
   deterministic version: the four stochastic variables X8..X11 are set to ZERO (BOPE's code; NOT to their means
   0.345 / 0.192 / 0 / 0), objectives f1..f9 as in BOPE's code, BOPE's fixed normalisation bounds.
   ``BOPE_CCmean``: the same with X8..X11 at their means (0.345, 0.192, 0, 0) — the deterministic "nominal" reading.
3. ``TRUSS25`` / ``TRUSS72`` / ``TRUSS120`` — BOCoDe's Truss25D, Truss72D_FourForces, Truss120D (structures from
   slientruss3d via BOCoDe), re-solved here by a batched, differentiable direct-stiffness method in torch whose
   geometry, supports, loads and member properties are CAPTURED from BOCoDe's own builder (``_capture``) and checked
   against slientruss3d (``check_truss``). Design = member cross-sectional areas on BOCoDe's bounds. Measured outcomes
   (larger is better): -weight, -KS(|sigma_j| / sigma_allow), -KS(delta_k / delta_allow): weight, peak stress utilisation
   and peak nodal displacement utilisation, aggregated by the Kreisselmeier-Steinhauser function (rho = 50, the usual
   smooth max of structural optimisation). sigma_allow / delta_allow and the displacement measure are BOCoDe's
   (25-bar: 40 ksi, max(|dx|,|dy|) <= 0.35 in at joints 0-5; 72-bar: 25 ksi, max(|dx|,|dy|) <= 0.25 in at joints
   4-19; 120-bar: 34.8 ksi, max_i |d_i| <= 0.1969 in over all free joints). Outcome normalisation: the package's
   percentile rule (problems.py), computed by the same code.
"""
from __future__ import annotations

import math
import warnings

import torch
from torch import Tensor

from .problems import RANGE_FILE, RANGE_N, RANGE_SEED, sobol
from .util import locked_json_update, read_json

RANGE_N_ENG = {"TRUSS25": 2**15, "TRUSS72": 2**14, "TRUSS120": 2**13}


class _Base:
    differentiable = True

    def outcomes(self, x01: Tensor) -> Tensor:
        return (self.raw(x01) - self.out_lo) / (self.out_hi - self.out_lo)

    def _x(self, x01: Tensor) -> Tensor:
        return self.lb + (self.ub - self.lb) * x01.to(torch.double)


# ----------------------------------------------------------------------------------------------- BOPE problems
class BopeVehicleSafety(_Base):
    name = "BOPE_VS"
    # BOPE repo, test_functions.NegativeVehicleSafety
    _YB = torch.tensor([[-1.7040e03, -1.1708e01, -2.6192e-01], [-1.6619e03, -6.2136e00, -4.2879e-02]], dtype=torch.double)

    def __init__(self):
        self.d, self.m_total = 5, 3
        self.lb, self.ub = torch.ones(5, dtype=torch.double), torch.full((5,), 3.0, dtype=torch.double)
        self.out_lo, self.out_hi = torch.zeros(3, dtype=torch.double), torch.ones(3, dtype=torch.double)

    @staticmethod
    def F(X: Tensor) -> Tensor:
        """BoTorch VehicleSafety.evaluate_true (minimisation form), copied term by term."""
        X1, X2, X3, X4, X5 = X.unbind(-1)
        f1 = 1640.2823 + 2.3573285 * X1 + 2.3220035 * X2 + 4.5688768 * X3 + 7.7213633 * X4 + 4.4559504 * X5
        f2 = (6.5856 + 1.15 * X1 - 1.0427 * X2 + 0.9738 * X3 + 0.8364 * X4 - 0.3695 * X1 * X4 + 0.0861 * X1 * X5
              + 0.3628 * X2 * X4 - 0.1106 * X1.pow(2) - 0.3437 * X3.pow(2) + 0.1764 * X4.pow(2))
        f3 = (-0.0551 + 0.0181 * X1 + 0.1024 * X2 + 0.0421 * X3 - 0.0073 * X1 * X2 + 0.024 * X2 * X3 - 0.0118 * X2 * X4
              - 0.0204 * X3 * X4 - 0.008 * X3 * X5 - 0.0241 * X2.pow(2) + 0.0109 * X4.pow(2))
        return torch.stack([f1, f2, f3], -1)

    def raw(self, x01: Tensor) -> Tensor:
        f = -self.F(self._x(x01))
        return (f - self._YB[0]) / (self._YB[1] - self._YB[0])

    def outcomes(self, x01: Tensor) -> Tensor:  # BOPE's normalisation IS the outcome scale
        return self.raw(x01)


class BopeCarCab(_Base):
    name = "BOPE_CC"
    _LB = [0.5, 0.45, 0.5, 0.5, 0.875, 0.4, 0.4]
    _UB = [1.5, 1.35, 1.5, 1.5, 2.625, 1.2, 1.2]
    _YB = torch.tensor([[-4.2150e01, -4.7829e-01, -1.1563e02, -7.2040e-03, -1.8255e-01, -1.0168e01, 2.7023e01, -8.0731e00, -6.4556e00],
                        [-16.0992, 0.9511, 112.7138, 0.2750, 0.1909, 14.4804, 28.9855, 0.5, 0.5]], dtype=torch.double)

    def __init__(self, stoch=(0.0, 0.0, 0.0, 0.0), name="BOPE_CC"):
        self.name = name
        self.stoch = stoch
        self.d, self.m_total = 7, 9
        self.lb, self.ub = torch.tensor(self._LB, dtype=torch.double), torch.tensor(self._UB, dtype=torch.double)
        self.out_lo, self.out_hi = torch.zeros(9, dtype=torch.double), torch.ones(9, dtype=torch.double)

    def F(self, X: Tensor) -> Tensor:
        """BOPE repo test_functions.CarCabDesign.evaluate_true before normalisation (already in maximisation form)."""
        X1, X2, X3, X4, X5, X6, X7 = X.unbind(-1)
        z = torch.zeros_like(X1)
        X8, X9, X10, X11 = (z + c for c in self.stoch)
        f = [None] * 9
        f[0] = -(1.98 + 4.9 * X1 + 6.67 * X2 + 6.98 * X3 + 4.01 * X4 + 1.75 * X5 + 0.00001 * X6 + 2.73 * X7)
        f[1] = 1 - (1.16 - 0.3717 * X2 * X4 - 0.00931 * X2 * X10 - 0.484 * X3 * X9 + 0.01343 * X6 * X10)
        f[2] = 0.32 - (0.261 - 0.0159 * X1 * X2 - 0.188 * X1 * X8 - 0.019 * X2 * X7 + 0.0144 * X3 * X5 + 0.87570001 * X5 * X10
                       + 0.08045 * X6 * X9 + 0.00139 * X8 * X11 + 0.00001575 * X10 * X11)
        f[3] = 0.32 - (0.214 + 0.00817 * X5 - 0.131 * X1 * X8 - 0.0704 * X1 * X9 + 0.03099 * X2 * X6 - 0.018 * X2 * X7
                       + 0.0208 * X3 * X8 + 0.121 * X3 * X9 - 0.00364 * X5 * X6 + 0.0007715 * X5 * X10 - 0.0005354 * X6 * X10
                       + 0.00121 * X8 * X11 + 0.00184 * X9 * X10 - 0.018 * X2 * X2)
        f[4] = 0.32 - (0.74 - 0.61 * X2 - 0.163 * X3 * X8 + 0.001232 * X3 * X10 - 0.166 * X7 * X9 + 0.227 * X2 * X2)
        tmp = ((28.98 + 3.818 * X3 - 4.2 * X1 * X2 + 0.0207 * X5 * X10 + 6.63 * X6 * X9 - 7.77 * X7 * X8 + 0.32 * X9 * X10)
               + (33.86 + 2.95 * X3 + 0.1792 * X10 - 5.057 * X1 * X2 - 11 * X2 * X8 - 0.0215 * X5 * X10 - 9.98 * X7 * X8 + 22 * X8 * X9)
               + (46.36 - 9.9 * X2 - 12.9 * X1 * X8 + 0.1107 * X3 * X10)) / 3
        f[5] = 32 - tmp
        f[6] = 32 - (4.72 - 0.5 * X4 - 0.19 * X2 * X3 - 0.0122 * X4 * X10 + 0.009325 * X6 * X10 + 0.000191 * X11 * X11)
        f[7] = 4 - (10.58 - 0.674 * X1 * X2 - 1.95 * X2 * X8 + 0.02054 * X3 * X10 - 0.0198 * X4 * X10 + 0.028 * X6 * X10)
        f[8] = 9.9 - (16.45 - 0.489 * X3 * X7 - 0.843 * X5 * X6 + 0.0432 * X9 * X10 - 0.0556 * X9 * X11 - 0.000786 * X11 * X11)
        return torch.stack(f, -1)

    def raw(self, x01: Tensor) -> Tensor:
        return (self.F(self._x(x01)) - self._YB[0]) / (self._YB[1] - self._YB[0])

    def outcomes(self, x01: Tensor) -> Tensor:
        return self.raw(x01)


# ----------------------------------------------------------------------------------------------- trusses
_TRUSS = {  # name: (bocode class, version kwarg, sigma_allow, delta_allow, displacement joints ('free' = all free), components)
    "TRUSS25": ("Truss25D", 40000.0, 0.35, list(range(6)), (0, 1)),
    "TRUSS72": ("Truss72D_FourForces", 25000.0, 0.25, list(range(4, 20)), (0, 1)),
    "TRUSS120": ("Truss120D", 34800.0, 0.1969, "free", (0, 1, 2)),
}
KS_RHO = 50.0
# BOCoDe's symmetry groupings (Truss25D: 8 groups; Truss72D: 16 groups; slices of member indices). A grouped problem
# "<NAME>g" has one design variable per group (all members of a group share its area) and uses the PARENT's outcome
# normalisation, so g(h) is the same function of the physical structure at both dimensions.
_GROUPS = {
    "TRUSS25": [[0], [1, 2, 3, 4], [5, 6, 7, 8], [9, 10], [11, 12], [13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]],
    "TRUSS72": [list(range(a, b)) for a, b in [(0, 4), (4, 12), (12, 16), (16, 18), (18, 22), (22, 30), (30, 34), (34, 36),
                                                (36, 40), (40, 48), (48, 52), (52, 54), (54, 58), (58, 66), (66, 70), (70, 72)]],
}
# Members on which the unmeasured part is defined in notes/33: the first member of groups 0, 1, 2 (ungrouped design
# coordinates below; in the grouped problem these are design coordinates 0, 1, 2).
S_MEMBERS = {"TRUSS25": (0, 1, 5), "TRUSS72": (0, 4, 12), "TRUSS120": (0, 1, 2)}


def _capture(bocode_name: str) -> dict:
    """Run BOCoDe's evaluate once at mid-range areas and capture the slientruss3d model it builds (joints, supports,
    members with E and density, loads) plus BOCoDe's own outputs at that design (for the check)."""
    import bocode
    from slientruss3d import truss as st

    cap = {}
    orig = st.Truss.Solve

    def solve(self):
        orig(self)
        cap["ser"] = self.Serialize()
        cap["disp"] = {k: v.tolist() for k, v in self.GetDisplacements().items()}
        cap["stress"] = dict(self.GetInternalStresses())
        cap["weight"] = float(self.weight)
        cap["dim"] = self.dim

    st.Truss.Solve = solve
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p = bocode.get_problem(bocode_name)()
            b = p.torch_bounds.to(torch.double)
            g = torch.Generator().manual_seed(5)
            x = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(b.shape[0], generator=g, dtype=torch.double)
            cap["x"] = x.tolist()
            cap["bounds"] = b.tolist()
            vals, cons = p.evaluate(x.reshape(1, -1))
            cap["bocode_vals"], cap["bocode_cons"] = vals.reshape(-1).tolist(), (cons.reshape(-1).tolist() if cons is not None else None)
    finally:
        st.Truss.Solve = orig
    return cap


class TorchTruss(_Base):
    def __init__(self, name: str, grouped: bool = False):
        bname, self.s_allow, self.d_allow, djoints, comps = _TRUSS[name]
        self.parent = name
        self.name = name + ("g" if grouped else "")
        cap = _capture(bname)
        self.cap = cap
        ser, dim = cap["ser"], cap["dim"]
        self.dim = dim
        P = torch.tensor([j[0] for j in ser["joint"]], dtype=torch.double)
        self.nJ = len(P)
        sup = [j[1] for j in ser["joint"]]
        fixed = torch.zeros(self.nJ, dim, dtype=torch.bool)
        for i, s in enumerate(sup):
            s = str(s).upper()
            if s in ("PIN", "1"):
                fixed[i] = True
            elif s.startswith("ROLLER"):
                fixed[i, "XYZ".index(s[-1])] = True
            elif s not in ("NO", "0"):
                raise ValueError(f"unknown support {s}")
        self.free = (~fixed).reshape(-1)
        con = torch.tensor([m[0] for m in ser["member"]], dtype=torch.long)
        mt = [m[1] for m in ser["member"]]
        self.E = torch.tensor([float(t["E"] if isinstance(t, dict) else t[1]) for t in mt], dtype=torch.double)
        self.rho = torch.tensor([float(t["rho"] if isinstance(t, dict) else t[2]) for t in mt], dtype=torch.double)
        F = torch.zeros(self.nJ, dim, dtype=torch.double)
        for jid, v in ser["force"]:
            F[jid] += torch.tensor(v, dtype=torch.double)
        self.Ff = F.reshape(-1)[self.free]
        dvec = P[con[:, 1]] - P[con[:, 0]]
        self.L = dvec.norm(dim=-1)
        c = dvec / self.L[:, None]
        nM = len(con)
        # B (nM x nDOF): elongation_j = B_j . u
        B = torch.zeros(nM, self.nJ * dim, dtype=torch.double)
        for j in range(nM):
            i0, i1 = con[j].tolist()
            B[j, i0 * dim:(i0 + 1) * dim] = -c[j]
            B[j, i1 * dim:(i1 + 1) * dim] = c[j]
        self.Bf = B[:, self.free]
        self.nM = nM
        self.d = nM
        b = torch.tensor(cap["bounds"], dtype=torch.double)
        self.lb, self.ub = b[:, 0], b[:, 1]
        self.member_of = None
        if grouped:
            grp = _GROUPS[name]
            gid = torch.empty(nM, dtype=torch.long)
            for k, ms in enumerate(grp):
                gid[ms] = k
            assert sorted(sum(grp, [])) == list(range(nM))
            self.member_of = gid  # member -> group
            self.d = len(grp)
            self.lb, self.ub = self.lb[[g[0] for g in grp]], self.ub[[g[0] for g in grp]]
        if djoints == "free":
            djoints = [i for i in range(self.nJ) if not bool(fixed[i].all())]
        self.djoints, self.comps = djoints, comps
        # map full DOF -> free index for displacement read-out
        idx = torch.full((self.nJ * dim,), -1, dtype=torch.long)
        idx[self.free] = torch.arange(int(self.free.sum()))
        self.didx = torch.stack([idx[torch.tensor([j * dim + k for k in comps])] for j in djoints])  # (nd, ncomp)
        if bool((self.didx < 0).any()):
            raise ValueError("displacement read-out at a fixed DOF")
        self.m_total = 3
        self.out_lo, self.out_hi = self._ranges()

    def solve(self, A: Tensor):
        """A: (n, nM) areas -> (weight (n,), stress (n, nM), free displacements (n, nfree))."""
        k = self.E / self.L * A  # (n, nM)
        K = torch.einsum("mi,nm,mj->nij", self.Bf, k, self.Bf)
        u = torch.linalg.solve(K, self.Ff.expand(A.shape[0], -1).unsqueeze(-1)).squeeze(-1)
        stress = self.E / self.L * (u @ self.Bf.T)
        weight = (self.rho * self.L * A).sum(-1)
        return weight, stress, u

    @staticmethod
    def ks(r: Tensor, rho: float = KS_RHO) -> Tensor:
        mx = r.max(-1, keepdim=True).values
        return (mx + torch.log(torch.exp(rho * (r - mx)).sum(-1, keepdim=True)) / rho).squeeze(-1)

    def responses(self, X: Tensor):
        shape = X.shape[:-1]
        A = X.reshape(-1, self.d)
        if self.member_of is not None:
            A = A[:, self.member_of]
        w, s, u = self.solve(A)
        sr = s.abs() / self.s_allow
        dr = u[:, self.didx].abs().amax(-1) / self.d_allow  # max over components per joint
        return w.reshape(shape), sr.reshape(*shape, -1), dr.reshape(*shape, -1)

    def raw(self, x01: Tensor) -> Tensor:
        w, sr, dr = self.responses(self._x(x01))
        return torch.stack([-w, -self.ks(sr), -self.ks(dr)], -1)

    def _ranges(self):
        if self.member_of is not None:  # grouped: parent's normalisation
            p = TorchTruss(self.parent)
            return p.out_lo, p.out_hi
        cache = read_json(RANGE_FILE)
        if self.name not in cache:
            n = RANGE_N_ENG.get(self.name, RANGE_N)
            X = sobol(n, self.d, RANGE_SEED)
            with torch.no_grad():
                F = torch.cat([self.raw(c) for c in X.split(1024)])
            q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
            entry = {"lo": q[0].tolist(), "hi": q[1].tolist(), "min": F.min(0).values.tolist(), "max": F.max(0).values.tolist(),
                     "n_sobol": n, "seed": RANGE_SEED, "rule": "0.5th / 99.5th percentile (eng_problems TorchTruss raw outcomes)", "d": self.d}
            cache = locked_json_update(RANGE_FILE, {self.name: entry})
        e = cache[self.name]
        return torch.tensor(e["lo"], dtype=torch.double), torch.tensor(e["hi"], dtype=torch.double)

    def check(self) -> dict:
        """Max relative differences to slientruss3d / BOCoDe at the captured design."""
        x = torch.tensor(self.cap["x"], dtype=torch.double).reshape(1, -1)
        if self.member_of is not None:
            return {"grouped": True}
        w, s, u = self.solve(x)
        cap = self.cap
        st = torch.tensor([cap["stress"].get(j, cap["stress"].get(str(j), 0.0)) for j in range(self.nM)], dtype=torch.double)
        full = torch.zeros(self.nJ * self.dim, dtype=torch.double)
        full[self.free] = u[0]
        dd = max(abs(full[int(j) * self.dim + k].item() - v[k]) for j, v in cap["disp"].items() for k in range(self.dim))
        return {"weight_rel": abs(w.item() - cap["weight"]) / cap["weight"], "stress_rel": float((s[0] - st).abs().max() / st.abs().max()),
                "disp_abs": dd, "bocode_obj_rel": abs(-w.item() - cap["bocode_vals"][0]) / cap["weight"] if cap["bocode_vals"] else None}


ENG = {
    "BOPE_VS": BopeVehicleSafety,
    "BOPE_CC": BopeCarCab,
    "BOPE_CCmean": lambda: BopeCarCab(stoch=(0.345, 0.192, 0.0, 0.0), name="BOPE_CCmean"),
    "TRUSS25": lambda: TorchTruss("TRUSS25"),
    "TRUSS72": lambda: TorchTruss("TRUSS72"),
    "TRUSS120": lambda: TorchTruss("TRUSS120"),
    "TRUSS25g": lambda: TorchTruss("TRUSS25", grouped=True),
    "TRUSS72g": lambda: TorchTruss("TRUSS72", grouped=True),
}


def _mopta08():  # notes/68a: MOPTA08 (BOCoDe binary, isolated runner); imported lazily so no other problem touches it
    from .mopta08_problem import Mopta08

    return Mopta08()


ENG["MOPTA08"] = _mopta08


def _hidim(name):  # drivers/hidim/PREREG.md: high-d BOCoDe engineering problems; imported lazily
    from .hidim_problems import HidimProblem

    return HidimProblem(name)


for _n in ("HD_MAZDA_SCA", "HD_MAZDA", "HD_TRUSS200") + tuple(f"HD_CEC_p{i}" for i in (6, 7, 26, 33, 44, 45, 46, 47, 48, 49, 50, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43)):
    ENG[_n] = (lambda n=_n: _hidim(n))
