import copy

import pytest

from pmpbo.methods import REGISTRY, MethodConfig, run
from pmpbo.methods.core import make_schedule
from pmpbo.task import TaskConfig

FAST = dict(n_init_comp=2, checkpoint_every=3, num_restarts=2, raw_samples=16, rec_raw=64, rec_restarts=2, mc_samples=16, pref_samples=2)
BUDGET = 6


def _strip(log):
    log = copy.deepcopy(log)
    log.pop("timing")
    for c in log["checkpoints"]:
        c.pop("wall_s")
    return log


def _run(method, seed, lam=1.0):
    return run(method, TaskConfig(lam=lam), MethodConfig(name=method, **FAST), BUDGET, seed)


from pmpbo.methods.baselines import BASELINES  # noqa: E402
from pmpbo.methods.baselines2 import BASELINES2  # noqa: E402
from pmpbo.methods.baselines3 import BASELINES3  # noqa: E402

_PORTED = set(BASELINES) | set(BASELINES2) | set(BASELINES3)  # the ported baselines have their own tests (test_baselines*.py)
PILOT = [m for m in sorted(REGISTRY) if "v2" not in m and "v3" not in m and m not in _PORTED]  # the v2 / v3 engines have their own tests (test_v2.py, test_v3.py)


@pytest.mark.parametrize("method", PILOT)
def test_same_seed_gives_identical_log_and_budget_accounting(method):
    a, b = _run(method, 0), _run(method, 0)
    assert _strip(a) == _strip(b)
    c = a["counts"]
    if method == "oracle":
        assert c["N_O"] == c["N_D"] == 0 and c["N_S"] == 10 + BUDGET
    else:
        assert c["N_O"] + c["N_D"] == BUDGET  # identical human budget for every method
        # bope_then_pick simulates only while it runs BOPE (first half of the budget)
        assert c["N_S"] == (0 if method == "pbo_eubo" else 10 + (BUDGET // 2) // 2 if method == "bope_then_pick" else 10 + BUDGET // 2)
        assert sum(q["type"] == "O" for q in a["queries"]) == c["N_O"]
        assert sum(q["type"] == "D" for q in a["queries"]) == c["N_D"]
        assert sum(q["type"] == "S" for q in a["queries"]) == c["N_S"]
        assert all(q["label"] in (0, 1) for q in a["queries"] if q["type"] in "OD")
    allowed = {"oracle": (0, 0), "bope": (BUDGET, 0), "pbo_eubo": (0, BUDGET), "sim_design_composite": (0, BUDGET)}
    if method in allowed:
        assert (c["N_O"], c["N_D"]) == allowed[method]
    else:
        assert (c["N_O"], c["N_D"]) == (BUDGET // 2, BUDGET // 2)
    assert [cp["n_human"] for cp in a["checkpoints"]] == [3, 6]
    for cp in a["checkpoints"]:
        assert cp["regret"] >= -1e-9 and abs(a["u_opt"] - cp["U_rec"] - cp["regret"]) < 1e-12
    assert a["versions"]["botorch"] and a["task"]["problem"] == "RE37"


def test_different_seeds_differ():
    assert _strip(_run("ours_two_phase", 0))["queries"] != _strip(_run("ours_two_phase", 1))["queries"]


def test_schedules():
    assert "".join(make_schedule("OD", 6, 0.5, "two_phase")) == "OOODDD"
    assert "".join(make_schedule("OD", 6, 0.5, "interleaved")) == "ODODOD"
    assert "".join(make_schedule("OD", 10, 0.3, "two_phase")) == "OOODDDDDDD"
    s = make_schedule("OD", 10, 0.3, "interleaved")
    assert s.count("O") == 3 and s[0] == "O"
    assert make_schedule("D", 4, 0.5, "two_phase") == ["D"] * 4
