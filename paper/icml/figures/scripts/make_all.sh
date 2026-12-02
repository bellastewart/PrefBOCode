#!/bin/bash
# Regenerate the figures from the logs (single thread; at most one process at a time on the login node).
# r10 (notes/80): results figures in the BOPE Fig. 3 family: fig_regret_curves.py (held-out d=50 curves, truss curves,
# appendix regret-vs-d) and fig_comparisons_vs_d.py (effort vs d, row of three). fig2_heldout_dimension / fig4 / fig5
# are superseded or not in the paper and are no longer rebuilt here.
set -e
cd "$(dirname "$0")"
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/pscratch/sd/i/istewart/prefbo_runs/paper_work/mplcfg XDG_CACHE_HOME=/pscratch/sd/i/istewart/prefbo_runs/paper_work/mplcfg
for f in fig1_concept fig_regret_curves fig_comparisons_vs_d; do
  echo "== $f"; $PY -W ignore $f.py | grep -E "\[save\]"
done
