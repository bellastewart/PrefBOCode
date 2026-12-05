# Run drivers and code versions added 2026-12-05

Each `code_*` folder is the exact source tree a set of runs used (the `code_version` hash in every run log identifies it).

| Folder | code_version | Used for |
|---|---|---|
| `code_v14_hidim` | 0099f9fa7b2ea494 | Natural high-dimensional problems (18 CEC, Mazda 2-car/3-car): MOCHI-Joint, PBO |
| `code_v14_hidim_btr` | 76212e... | Same problems: MOCHI-Staged and the baselines (MPBO, Guess-g, Given-g) |
| `code_v15_ttm`, `code_v15_ttm_btr` | | Copies of v14 with one change: `--g-params` (targets for `target_then_min`). MOPTA08 target-then-minimize robustness check |
| `code_v16_review` | c9092d9ead92ad59 | Copy of v5_R3 (the code of the d=50 test-problem results, e450d3c649c72ddc) plus: simulator-informed PBO (`sipbo_v3`, `sipbo_v3_knownS`: one preference GP on [x, h_hat(x)]) and per-comparison noise multipliers (`--s-mult-O`, `--s-mult-D`; methods are not told) |

Drivers:
- `hidim/`: screening, task lists and job scripts of the natural-problem runs (PREREG.md, REPORT.md).
- `mopta08/`, `mopta08_ttm/`: MOPTA08 screening (Chebyshev; target-then-minimize). The MOPTA08 binary is not included.
- `review16/`: experiments from the external review (simulator-informed PBO; outcome comparisons with 0.5x / 0.25x noise; design comparisons with 2x noise), the reproducibility gate and `analyze.py`.

BikeBench code is not included (no licence; must not be redistributed).
