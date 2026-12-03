#!/bin/bash
# notes/68: BtR copy checks (debug node). (1) bope_then_refine reproduces its frozen RE33 log (suite_baselines2);
# (2) pbo_v3 on TRUSS25 (seed 10) reproduces v5_truss_conf; (3) bope_then_refine on MOPTA08 cell A, dev seed 0, budget 30
# (20 outcome + 10 design comparisons: both phases), timing and memory.
set -u
R=/pscratch/sd/i/istewart/prefbo_runs; W=$R/workcopies/v8_mopta08_btr; O=$R/v8_mopta08_smoke/btr
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1
cd $W; mkdir -p $O/re33 $O/truss $O/mopta
(/usr/bin/time -f "%e s %M KB RE33" python -W ignore -m pmpbo.run --problem RE33 --g chebyshev --a bump --a-coords 0 1 2 --lam 0.821 --target-err 0.3 --method bope_then_refine --seed 0 --budget 100 --checkpoint-every 10 --out $O/re33 >/dev/null) 2>&1 | tail -1 &
(/usr/bin/time -f "%e s %M KB TRUSS25" python -W ignore -m pmpbo.run --problem TRUSS25 --g chebyshev --a bump --a-coords 9 11 13 --held-back none --lam 2.27 --target-err 0.3 --method pbo_v3 --seed 10 --budget 100 --checkpoint-every 10 --out $O/truss >/dev/null) 2>&1 | tail -1 &
(/usr/bin/time -f "%e s %M KB MOPTA" python -W ignore -m pmpbo.run --problem MOPTA08 --g chebyshev --a bump --a-coords 0 1 2 --held-back none --lam 1.31 --target-err 0.3 --method bope_then_refine --seed 0 --budget 30 --checkpoint-every 10 --out $O/mopta >/dev/null) 2>&1 | tail -3 &
wait
C=$R/drivers/truss_simbase/compare_repro.py
python -I $C $R/suite_baselines2/RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_refine__b100__s0.json $O/re33/*.json
python -I $C $R/v5_truss_conf/TRUSS25_chebyshev_bump_lam2.27_dnat_121ee4__pbo_v3__b100__s10.json $O/truss/*.json
python -I -c "
import json,glob
for f in glob.glob('$O/mopta/*.json'):
    a=json.load(open(f)); s=a['noise_scale_s']; print('MOPTA BtR', a['counts'], [round(c['regret']/s,2) for c in a['checkpoints']], a['timing']['total'], a['code_version'])"
