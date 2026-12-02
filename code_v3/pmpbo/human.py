"""Simulated Bradley-Terry human for both comparison types.

    outcome comparison:  P(y  preferred to y')  = sigmoid((g(y)  - g(y'))  / s)
    design  comparison:  P(x  preferred to x')  = sigmoid((U(x)  - U(x'))  / s)
    (constrained tasks, v3: U is replaced by the penalised utility U_c of ``Task.U_c``
    unless ``human='u_only'``; outcome comparisons show the measured objectives only and
    are answered with g, whatever the feasibility of the designs behind them)

Noise-scale rule: ``s`` comes from ``Task._noise_scale`` (error rate
``target_err`` = 0.2 by default on random pairs among the top 10% of designs).

Robustness options (both off by default):
* ties (Davidson 1970): with p = P(first preferred), q = 1 - p,
  ``P(tie) = nu * sqrt(p q) / (1 + nu * sqrt(p q))`` and the remaining mass is
  split p : q. A tie is reported as such and then resolved by a fair coin so
  that every method still receives a binary label (PairwiseGP has no tie
  likelihood); the returned record keeps ``tie=True``.
* extra flips: after everything else the binary label is flipped with
  probability ``flip_prob``.

Labels: ``1`` means the FIRST option was chosen, ``0`` the second.
The human has its own ``numpy`` Generator, seeded independently of torch.
"""
from __future__ import annotations

import numpy as np
import torch
from torch import Tensor


def bt_prob(delta: float, s: float) -> float:
    """P(first preferred) for utility difference ``delta`` and noise scale ``s``."""
    return float(1.0 / (1.0 + np.exp(-delta / s)))


def label_probs(delta: float, s: float, tie_nu: float = 0.0, flip_prob: float = 0.0) -> dict:
    """Exact probabilities of the reported outcome: P(label=1), P(tie)."""
    p = bt_prob(delta, s)
    r = tie_nu * np.sqrt(p * (1 - p))
    p_tie = r / (1 + r)
    p1 = p * (1 - p_tie) + 0.5 * p_tie  # after the coin flip on ties
    p1 = p1 * (1 - flip_prob) + (1 - p1) * flip_prob
    return {"p_first": p1, "p_tie": p_tie}


class Human:
    def __init__(self, task, seed: int):
        self.task = task
        self.s = task.s
        self.nu = task.cfg.tie_nu
        self.flip = task.cfg.flip_prob
        self.rng = np.random.default_rng([int(seed), 7919])

    def _draw(self, delta: float) -> dict:
        p = bt_prob(delta, self.s)
        r = self.nu * np.sqrt(p * (1 - p))
        tie = bool(self.rng.random() < r / (1 + r)) if self.nu > 0 else False
        if tie:
            label = int(self.rng.random() < 0.5)
        else:
            label = int(self.rng.random() < p)
        if self.flip > 0 and self.rng.random() < self.flip:
            label = 1 - label
        return {"label": label, "tie": tie}

    def compare_outcomes(self, y1: Tensor, y2: Tensor) -> dict:
        """Ceteris-paribus comparison of two outcome vectors (shape (m,))."""
        with torch.no_grad():
            g = self.task.g(torch.stack([y1, y2]).to(torch.double))
        return self._draw(float(g[0] - g[1]))

    def compare_designs(self, x1: Tensor, x2: Tensor) -> dict:
        """Overall comparison of two designs (shape (D,))."""
        with torch.no_grad():
            # constrained tasks, main setting: the engineer's penalised utility U_c (task.U_human); otherwise U
            u = self.task.U_human(torch.stack([x1, x2]).to(torch.double))
        return self._draw(float(u[0] - u[1]))
