"""Survey BOCoDe multi-objective and/or constrained engineering problems.

Evaluates each candidate once at a random in-bounds point (seed 0), measures
evaluation time, and tests torch-differentiability. Writes a CSV.

Usage: python survey_bocode.py OUT.csv
Problems that download and execute unverified precompiled binaries (Mazda*,
MOPTA08Car) or need an extra we did not install are NOT evaluated; they are
listed with the reason.
"""
import signal
import sys
import time
import warnings

warnings.filterwarnings("ignore")
import pandas as pd
import torch

import bocode

torch.set_num_threads(2)
SKIP = {
    "Mazda": "not run: downloads+executes precompiled binary (mazda_mop, no sha256 pinned) from HF; needs bocode[mazda]",
    "Mazda_SCA": "not run: downloads+executes precompiled binary (mazda_mop_sca, no sha256 pinned) from HF; needs bocode[mazda]",
    "MOPTA08Car": "not run: downloads+executes precompiled binary (mopta08_elf64.bin, no sha256 pinned) from HF",
    "PowerElectronics": "not run: needs engibench[electronics] (not installed; not a bocode extra on PyPI metadata 'all')",
}
# Manual annotation: does the design vector describe physical geometry on which a
# manufacturability proxy (standard-size closeness, min-feature, tolerance sensitivity) makes sense?
GEOM = {
    "RE21": "y: 4 bar cross-section areas (four-bar truss); standard stock areas",
    "RE22": "y: rebar area, beam width, depth; rebar area is discrete-stock in the original",
    "RE23": "y: shell/head thickness (multiples of 0.0625 in in the original), radius, length",
    "RE24": "y: flange thickness + beam height (hatch cover); only d=2",
    "RE25": "y: wire diameter (standard gauge list in the original), coil diameter, number of coils",
    "RE31": "y: 2 member areas + vertical position (two-bar truss)",
    "RE32": "y: weld height/length, bar thickness/width (welded beam); standard plate thicknesses",
    "RE33": "y: inner/outer disc radius, number of friction surfaces (+ engaging force)",
    "RE34": "y: 5 sheet-metal thicknesses of crash members; standard sheet gauges",
    "RE35": "y: face width, module, teeth count, shaft lengths/diameters (speed reducer); standard modules/shaft diameters",
    "RE36": "y: 4 gear tooth counts (integer in the original) - proxy = integrality/standard tooth counts only",
    "RE37": "weak: normalized injector geometry ratios in [0,1] (hydrogen flow angle, areas, post tip thickness); no physical units",
    "RE41": "y: 7 structural member thicknesses (B-pillar, floor, door beam...); sheet gauges",
    "RE42": "weak: ship main dimensions (L, B, D, T, Cb, speed); geometric but not 'manufacturing feature' scale",
    "RE61": "n: water-resource planning variables, not geometry",
    "RE91": "y: 7 car-cab member thicknesses (note: RE91 has stochastic extra variables in the original)",
    "CRE21": "y: 2 member areas + vertical position (two-bar truss)",
    "CRE22": "y: welded beam dimensions",
    "CRE23": "y: disc brake radii / friction surfaces",
    "CRE24": "y: speed reducer dimensions",
    "CRE25": "y: 4 gear tooth counts - integrality proxy only",
    "CRE31": "y: 7 member thicknesses (car side impact)",
    "CRE32": "weak: ship main dimensions",
    "CRE51": "n: water-resource planning",
    "CarSideImpact": "y: 7 member thicknesses",
    "BotorchCarSideImpact": "y: 7 member thicknesses",
    "VehicleSafety": "y: 5 sheet thicknesses of crash members",
    "WeldedBeam": "y: weld height/length, bar thickness/width",
    "WeldedBeamSO": "y: weld height/length, bar thickness/width",
    "DiscBrake": "y: disc radii, friction surfaces",
    "TwoBarTruss": "y: member area + geometry (d=2)",
    "ThreeTruss": "y: 2 bar areas (d=2)",
    "WaterResources": "n: planning variables",
    "Penicillin": "n: process operating conditions",
    "PressureVessel": "y: thicknesses in 0.0625-in multiples (mixed), radius, length",
    "PressureVesselContinuous": "y: thicknesses, radius, length",
    "CompressionSpring": "y: wire diameter, coil diameter, coils",
    "HelicalSpring": "y: wire diameter from standard list (mixed), coil diameter, coils",
    "SpeedReducer": "y: gear module/teeth/shaft dimensions (mixed)",
    "SpeedReducerContinuous": "y: gear module/teeth/shaft dimensions",
    "ReinforcedConcreteBeam": "y: rebar area (discrete), width, depth",
    "ReinforcedConcreteBeamContinuous": "y: rebar area, width, depth",
    "CantileverBeam": "y: 5 segment widths + heights",
    "SteppedCantileverBeam": "y: 5 segment widths + heights (standard sizes, mixed)",
    "Car": "y: member thicknesses + materials (mixed)",
    "CarContinuous": "y: member thicknesses",
    "HeatExchanger": "n: flows/temperatures/areas of a network",
    "PEARL": "n/weak: space-platform system-level sizing",
    "SatelliteDesign": "n: mission-level parameters",
    "Sellar": "n: MDO toy",
    "Truss10D": "y: 10 bar cross-section areas; standard stock",
    "Truss25D": "y: 25 bar areas",
    "Truss72D_FourForces": "y: 72 bar areas",
    "Truss72D_SingleForce": "y: 72 bar areas",
    "Truss120D": "y: 120 bar areas",
    "Truss200D": "y: 200 bar areas",
    "Mazda": "y: 222 part thicknesses",
    "Mazda_SCA": "y: 148 part thicknesses",
    "MOPTA08Car": "y: 124 part gauges/shape variables",
    "PowerElectronics": "n: circuit component values",
}
MODACT_GEOM = "y: per-stage gear module, tooth counts, face width, shaft/axis positions (standard modules, min tooth size)"
CEC_GEOM = {15: "y: speed reducer", 17: "y: spring", 18: "y: pressure vessel", 19: "y: welded beam", 20: "y: three-bar truss",
            21: "y: clutch-brake radii/thickness", 22: "y: planetary gear teeth/modules", 23: "y: pulley diameters/width",
            24: "y: gripper link lengths", 25: "y: bearing radii", 26: "y: gearbox teeth/positions", 27: "y: 10 bar areas",
            28: "y: rolling bearing geometry", 30: "y: spring", 33: "weak: 30 element densities (topology opt)"}


class Timeout(Exception):
    pass


def _alarm(*_):
    raise Timeout()


signal.signal(signal.SIGALRM, _alarm)


def geom(name):
    if name in GEOM:
        return GEOM[name]
    if name[:2] in ("CS", "CT"):
        return MODACT_GEOM
    if name.startswith("CEC2020_p"):
        k = int(name.split("_p")[1].split("_")[0])
        return CEC_GEOM.get(k, "n: process/power-system/feed-ration variables, not part geometry")
    return "?"


def survey(name):
    meta = bocode.get_metadata(name)
    row = dict(name=name, real_name=meta.get("real_name"), suite=meta.get("suite"), d=meta.get("dim"),
               m=meta.get("num_objectives"), n_constraints=meta.get("num_constraints"),
               input_type=meta.get("input_type"), external_dependency=meta.get("extra") or "none",
               bounds_available=meta.get("bounds") is not None, ran_ok=False, eval_ms_single=None,
               eval_ms_batch100_total=None, torch_differentiable=None, output_shape=None, finite=None, error="")
    row["geometry_supports_manufacturability_proxy"] = geom(name)
    if name in SKIP:
        row["error"] = SKIP[name]
        return row
    signal.alarm(20)
    try:
        prob = bocode.get_problem(name)()
        row["d"], row["m"], row["n_constraints"] = prob.dim, prob.num_objectives, prob.num_constraints
        row["bounds_available"] = prob.torch_bounds is not None
        torch.manual_seed(0)
        b = prob.torch_bounds.to(torch.double)
        X = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(1, prob.dim, dtype=torch.double)
        X = prob.enforce_variable_types(X)
        t0 = time.perf_counter()
        vals, cons = prob.evaluate(X)
        first = time.perf_counter() - t0
        ts = [first]
        if first < 1.0:
            for _ in range(4):
                t0 = time.perf_counter(); prob.evaluate(X); ts.append(time.perf_counter() - t0)
        row["eval_ms_single"] = round(1e3 * sorted(ts)[len(ts) // 2], 3)
        row["output_shape"] = f"obj{tuple(vals.shape)} con{tuple(cons.shape)}"
        row["finite"] = bool(torch.isfinite(vals).all() and torch.isfinite(cons).all())
        row["ran_ok"] = True
        if first < 0.1:
            Xb = b[:, 0] + (b[:, 1] - b[:, 0]) * torch.rand(100, prob.dim, dtype=torch.double)
            Xb = prob.enforce_variable_types(Xb)
            try:
                t0 = time.perf_counter(); prob.evaluate(Xb)
                row["eval_ms_batch100_total"] = round(1e3 * (time.perf_counter() - t0), 3)
            except Timeout:
                raise
            except Exception as e:  # noqa: BLE001
                row["error"] += f"batch100 failed: {type(e).__name__}: {str(e)[:80]}; "
        # differentiability: does autograd flow from X to objectives?
        try:
            Xg = X.clone().requires_grad_(True)
            v, c = prob.evaluate(Xg)
            if not v.requires_grad:
                row["torch_differentiable"] = "no (output detached from graph)"
            else:
                (g,) = torch.autograd.grad(v.sum(), Xg, allow_unused=True)
                if g is None:
                    row["torch_differentiable"] = "no (grad None)"
                elif not torch.isfinite(g).all():
                    row["torch_differentiable"] = "partial (non-finite grad at test point)"
                else:
                    nz = int((g != 0).sum())
                    cg = c.requires_grad if c.numel() else "n/a"
                    row["torch_differentiable"] = f"yes (obj grad nonzero in {nz}/{prob.dim} dims; constraints in graph: {cg})"
        except Timeout:
            raise
        except Exception as e:  # noqa: BLE001
            row["torch_differentiable"] = f"no ({type(e).__name__}: {str(e)[:80]})"
    except Timeout:
        row["error"] += "TIMEOUT >20s (construct+evaluate)"
    except BaseException as e:  # noqa: BLE001
        row["error"] += f"{type(e).__name__}: {str(e)[:200]}"
    finally:
        signal.alarm(0)
    return row


if __name__ == "__main__":
    out = sys.argv[1]
    names = []
    for meta in bocode.list_metadata():
        if str(meta.get("application")) not in ("Engineering", "EngiBench"):
            continue
        if (meta.get("num_objectives") or 0) >= 2 or (meta.get("num_constraints") or 0) > 0:
            names.append(meta["name"])
    rows = []
    for n in names:
        r = survey(n)
        rows.append(r)
        print(n, r["d"], r["m"], r["n_constraints"], r["ran_ok"], r["eval_ms_single"], r["torch_differentiable"], r["error"], flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False)
    print("wrote", out, len(df), "rows; ran_ok:", int(df.ran_ok.sum()))
