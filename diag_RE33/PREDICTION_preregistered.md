# Prediction written BEFORE the test runs (2026-11-30, ~15:27; before any RE34-lifted or RE41-d50 run existed)

Mechanism under test (from tables t2/t3): the ours − PBO-v2 gain sits in the measured part g∘h and is governed by
comparisons per design variable n/d, not by the problem: at n/d <= 3 it is −1.1 to −1.8 s on every lifted RE37 arm
and on RE33 alike (n/d = 1.2: RE37 −1.76, −1.11, −1.47, −1.28, −1.38; RE33 −1.30). The total gap equals that gain
plus an a-part difference that is ~0 on RE33 and +0.3..+1.0 s on RE37 with d_a = 4.

Test tasks (E2 design: bump on coordinates 0–3, lambda = 1, budget 60, default simulations, d = 50, seeds 0–9,
methods ours_v2_beta1 and pbo_v2_beta1, snapshot code unchanged):
 T1  RE34 lifted d = 50  (a problem never lifted before; m = 2 measured outcomes)
 T2  RE41 lifted d = 50  (lifted before only at d <= 20, where the g∘h gain was ABSENT: +0.2, +0.4 s)

Predictions at 60 comparisons (ours − PBO v2, in noise scales s):
 P1 (T1): g∘h-part difference between −0.6 and −2.2 s (point −1.4), negative in >= 7 of 10 seeds.
          FALSIFIED if the mean is above −0.4 s.
 P2 (T1): a-part difference between −0.3 and +1.0 s (not predicted more sharply; I have no validated index for it).
 P3 (T2): the n/d rule alone predicts the same −0.6..−2.2 s on RE41. The d <= 20 RE41 data say there is a
          problem-specific exception (m = 3 outcomes, g harder to learn). If T2 shows >= −0.4 s, the n/d index is
          NOT sufficient and the gain is conditional on the problem (outcome dimension is the leading suspect).
          I rate this roughly 50/50 and say so in advance.
