#!/bin/bash
# Regenerate all five figures from the logs (single thread; at most one process at a time on the login node).
set -e
cd "$(dirname "$0")"
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for f in fig1_concept fig2_heldout_dimension fig4_family fig5_breadth; do
  echo "== $f"; $PY -W ignore $f.py | grep -E "\[save\]|K7 complete|panels"
done
