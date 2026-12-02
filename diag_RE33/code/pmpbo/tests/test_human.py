import numpy as np
import pytest
import torch

from pmpbo.human import Human, bt_prob, label_probs
from pmpbo.task import Task, TaskConfig


def _freq(human, fn, a, b, n=20000):
    return np.mean([fn(a, b)["label"] for _ in range(n)])


@pytest.mark.parametrize("lam", [0.0, 1.0])
def test_design_and_outcome_label_frequencies_match_bradley_terry(lam):
    task = Task(TaskConfig(lam=lam))
    human = Human(task, seed=3)
    X = torch.tensor([[0.2, 0.7, 0.4, 0.1], [0.25, 0.6, 0.45, 0.2]], dtype=torch.double)
    n = 20000
    # design comparison -> U
    p = bt_prob(float(task.U(X)[0] - task.U(X)[1]), task.s)
    assert 0.02 < p < 0.98  # informative pair
    f = _freq(human, human.compare_designs, X[0], X[1], n)
    assert abs(f - p) < 4 * np.sqrt(p * (1 - p) / n)
    # outcome comparison -> g only
    Y = task.h(X)
    pg = bt_prob(float(task.g(Y)[0] - task.g(Y)[1]), task.s)
    f = _freq(human, human.compare_outcomes, Y[0], Y[1], n)
    assert abs(f - pg) < 4 * np.sqrt(pg * (1 - pg) / n)
    if lam > 0:
        assert abs(p - pg) > 1e-3  # the two query types really differ when a matters


def test_ties_and_flips_match_documented_probabilities():
    task = Task(TaskConfig(lam=1.0, tie_nu=1.0, flip_prob=0.1))
    human = Human(task, seed=5)
    X = torch.tensor([[0.2, 0.7, 0.4, 0.1], [0.22, 0.68, 0.4, 0.12]], dtype=torch.double)
    delta = float(task.U(X)[0] - task.U(X)[1])
    exp = label_probs(delta, task.s, tie_nu=1.0, flip_prob=0.1)
    n = 20000
    res = [human.compare_designs(X[0], X[1]) for _ in range(n)]
    f1, ft = np.mean([r["label"] for r in res]), np.mean([r["tie"] for r in res])
    assert abs(f1 - exp["p_first"]) < 4 * np.sqrt(0.25 / n)
    assert abs(ft - exp["p_tie"]) < 4 * np.sqrt(0.25 / n)
    assert exp["p_tie"] > 0.2


def test_human_is_seeded():
    task = Task(TaskConfig())
    X = torch.tensor([[0.2, 0.7, 0.4, 0.1], [0.22, 0.68, 0.4, 0.12]], dtype=torch.double)  # a close call
    a = [Human(task, 1).compare_designs(X[0], X[1])["label"] for _ in range(1)]
    h1, h2, h3 = Human(task, 1), Human(task, 1), Human(task, 2)
    s1 = [h1.compare_designs(X[0], X[1])["label"] for _ in range(200)]
    s2 = [h2.compare_designs(X[0], X[1])["label"] for _ in range(200)]
    s3 = [h3.compare_designs(X[0], X[1])["label"] for _ in range(200)]
    assert s1 == s2 and s1 != s3 and a[0] == s1[0]


@pytest.mark.parametrize("target", [0.2, 0.3])  # 0.2: pilot rule (robustness setting); 0.3: v2 default
def test_noise_scale_rule(target):
    task = Task(TaskConfig(target_err=target))
    from pmpbo.problems import sobol
    from pmpbo.task import STATS_N, STATS_SEED

    gh = task.g(task.h(sobol(STATS_N, 4, STATS_SEED)))
    top = gh.sort(descending=True).values[: STATS_N // 10]
    i, j = torch.triu_indices(len(top), len(top), 1)
    err = torch.sigmoid(-(top[i] - top[j]).abs() / task.s).mean().item()
    assert abs(err - target) < 1e-3
