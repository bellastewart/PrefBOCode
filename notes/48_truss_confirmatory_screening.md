# 48 — Truss confirmatory block: H-cell screening and fixed λ (2026-11-30)

Operator record for the frozen pre-registration notes/47 (sha256
`d2681f8ddf67205c2079c1d5e8245037cb62a1c9c6c80cebde3cedb9dd882384`, recorded in
`notes/47_prereg_truss_confirmatory_FROZEN.sha256` at 2026-11-30T23:15:19-08:00, before screening). Applied exactly as
frozen; no choice was made. No method run, smoke run or result of this block existed when this note was written.

## Screening run
- Slurm job **62343797** (interactive QOS, 1 node, nid200185), one process.
- Wrapper `/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/screen_truss_conf.py`, sha256
  `3b5615fc0c55c2416267abf85ca2046298bc8cd1c5d165fcdcd39703d84a6b90` (matches notes/47 §3).
- Working copy `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_bopeprobs_truss_conf`; caches written only there
  (the snapshot's `pmpbo/data/*.json` mtimes are unchanged, 19:40–19:53).
- Output `/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/screen_rows.json` (sha256
  `8fbbece944e884a4615fd9b5e0204dbdd70b43821df2ecba3d884f6b47ceba8d`); stdout in
  `/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/trconf_screen.out`.
- After screening: `diff -r --exclude=data --exclude=__pycache__` snapshot vs working copy is **empty**; the copy's
  `code_version()` is **9f44b6cd13255cf5**.

## Outcome (pass rule of notes/47 §3: λ matched and `fails` ⊆ {near-maximiser check, cube-centre check})

| H cell | a_coords | λ (fixed) | fails | pass |
| --- | --- | --- | --- | --- |
| TRUSS25 Chebyshev | 9 11 13 | **2.27** | min cost over near-maximisers >= 3 s | **yes** |
| TRUSS72 Chebyshev | 16 18 22 | **3.4** | min cost over near-maximisers >= 3 s | **yes** |
| TRUSS120 Chebyshev | 60 61 62 | **1.03** | min cost over near-maximisers >= 3 s | **yes** |

- All three first choices pass, so no fallback was screened. **K = 6.**
- (The `pass` field returned by `screen_one` is its own stricter all-checks flag; the frozen rule is `prereg_pass`.
  The R cells were admitted the same way.)
- R cells keep λ = 0.891 / 0.747 / 3.58.

## Verbatim rows (JSON, as returned, plus `screen_wall_s`, `code_version`, `prereg_pass`)

```
{"problem": "TRUSS25", "g": "chebyshev", "a": "bump", "a_coords": [9, 11, 13], "lift_d": null, "d": 25, "d_native": 25, "m": 3, "m_total": 3, "s": 0.013144056025321897, "std_g": 0.05296670878075912, "c_a": 0.6674971765912868, "differentiable": true, "d_a": 3, "eval_ms_single": 0.2558469772338867, "eval_ms_batch4096": 24.94359016418457, "gh_max": -0.05092516275149596, "lam": 2.27, "centre_s": 14.303815732647745, "key": "{\"a\": \"bump\", \"a_K\": 2, \"a_coords\": [9, 11, 13], \"g\": \"chebyshev\", \"g_params\": {}, \"held_back\": null, \"problem\": \"TRUSS25\", \"target_err\": 0.3}|lam=2.27|pad=None", "short": "TRUSS25_chebyshev_bump_lam2.27_dnat_121ee4", "u_opt": -0.054150780192324326, "sdU_s": 10.396984652335883, "err_random": 0.03866267297380738, "cost_s": 9.99913860438728, "corner_s": 17.792725267000666, "corner_exact": false, "n_boundary": 10, "boundary_share": 0.4, "uopt_check_s": -9.809899368773551e-08, "cost_min_s": 2.2711529711357406, "cost_max_s": 17.147815127350203, "n_near_starts": 7, "matched": true, "fails": ["min cost over near-maximisers >= 3 s"], "pass": false, "screen_wall_s": 15.285227060317993, "code_version": "9f44b6cd13255cf5", "prereg_pass": true}
{"problem": "TRUSS72", "g": "chebyshev", "a": "bump", "a_coords": [16, 18, 22], "lift_d": null, "d": 72, "d_native": 72, "m": 3, "m_total": 3, "s": 0.016251158505050545, "std_g": 0.06373286399888496, "c_a": 0.8031667639956936, "differentiable": true, "d_a": 3, "eval_ms_single": 0.27788877487182617, "eval_ms_batch4096": 163.30718994140625, "gh_max": -0.0014561248054073377, "lam": 3.4, "centre_s": 17.42503130380857, "key": "{\"a\": \"bump\", \"a_K\": 2, \"a_coords\": [16, 18, 22], \"g\": \"chebyshev\", \"g_params\": {}, \"held_back\": null, \"problem\": \"TRUSS72\", \"target_err\": 0.3}|lam=3.4|pad=None", "short": "TRUSS72_chebyshev_bump_lam3.4_dnat_6c0a38", "u_opt": -0.0021048616508106445, "sdU_s": 14.362207332542601, "err_random": 0.027262031533178598, "cost_s": 10.088716141590742, "corner_s": 15.150843632274992, "corner_exact": false, "n_boundary": 12, "boundary_share": 0.16666666666666666, "uopt_check_s": -0.015853530858863457, "cost_min_s": -0.06506799560501766, "cost_max_s": 28.802833383339383, "n_near_starts": 7, "matched": true, "fails": ["min cost over near-maximisers >= 3 s"], "pass": false, "screen_wall_s": 64.59499454498291, "code_version": "9f44b6cd13255cf5", "prereg_pass": true}
{"problem": "TRUSS120", "g": "chebyshev", "a": "bump", "a_coords": [60, 61, 62], "lift_d": null, "d": 120, "d_native": 120, "m": 3, "m_total": 3, "s": 0.016521097478926217, "std_g": 0.057267990276727264, "c_a": 0.7216530915163465, "differentiable": true, "d_a": 3, "eval_ms_single": 0.4579901695251465, "eval_ms_batch4096": 970.085620880127, "gh_max": 0.0006725884359824463, "lam": 1.03, "centre_s": 12.317944948265097, "key": "{\"a\": \"bump\", \"a_K\": 2, \"a_coords\": [60, 61, 62], \"g\": \"chebyshev\", \"g_params\": {}, \"held_back\": null, \"problem\": \"TRUSS120\", \"target_err\": 0.3}|lam=1.03|pad=None", "short": "TRUSS120_chebyshev_bump_lam1.03_dnat_05db47", "u_opt": 0.000296210300070163, "sdU_s": 5.020120765755182, "err_random": 0.08145057945563428, "cost_s": 10.02523520166669, "corner_s": 15.255146617363684, "corner_exact": false, "n_boundary": 18, "boundary_share": 0.15, "uopt_check_s": -0.006335035900166267, "cost_min_s": 8.474433935208694e-09, "cost_max_s": 16.12405124246923, "n_near_starts": 7, "matched": true, "fails": ["min cost over near-maximisers >= 3 s"], "pass": false, "screen_wall_s": 87.93225479125977, "code_version": "9f44b6cd13255cf5", "prereg_pass": true}
```

## Task files (notes/47 §8)
Generated by `drivers/truss_conf/make_tasks.py` (sha256 `4f5d6664…ce0a2`, matches notes/47) into
`/global/u2/i/istewart/prefBO/results_v5/tasks_truss_conf/`:

| file | lines | sha256 |
| --- | --- | --- |
| N1_truss120_s10-19.tasks | 120 | fbfa74437e6f580f699d102bfad535ae97078e8ee38d88722981cabc2ce72e97 |
| N2_truss120_s20-29.tasks | 120 | 4a335080cd2788712924ef6d2af6d044f215b30f26d0d875d7426eb147f75d06 |
| N3_truss25_72.tasks | 480 | c95171eb8bc7f36f06796b7214b3e706fb6b96d0add9161f46fdbbe6857ba6a8 |

720 lines = 6 cells × 6 arms × 20 seeds (10–29), as pre-registered; 20 lines per (cell, arm); no duplicate lines.

## Launch record (counts only; no outcome was opened)
- Slurm job **62344020** (interactive QOS, 3 nodes nid[200190-200192], `-t 03:00:00`), working copy
  `workcopies/v5_bopeprobs_truss_conf`, TAGs `trconf_N1/N2/N3` (NPAR 96/96/126). Started 2026-11-30 23:19 PST; finished
  00:13 PST (elapsed 54:46). Step peak MaxRSS 65 / 85 / 67 GB per node.
- Result files in `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf`: **720 / 720 task lines**; 120 per cell and
  20 per (cell, arm) for all 36 pairs (counted by filename).
- `FAILED:` lines in `slurm_logs/trconf_N{1,2,3}_62344020.runs.err`: **0 / 0 / 0** (files empty; no WARM FAILED).
- No reruns needed. Code-hash and N_O checks are left to the independent analyst (notes/47 §6).
