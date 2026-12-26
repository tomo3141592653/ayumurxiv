#!/bin/bash
# Runs all checks of the paper. Usage: bash run_all.sh   (about 12 minutes)
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-4}
PY=${PYTHON:-python3}
mkdir -p out
for s in weak_coupling far_field gpv_check convex_example lemma2_check lemma_finite_n independent_check sumrule make_figure; do
  echo "== $s.py"
  $PY $s.py > out/$s.txt 2>&1 || { echo "FAILED: $s.py (see out/$s.txt)"; exit 1; }
  tail -n 3 out/$s.txt
done
echo "== bootstrap_gap.py 5"
$PY bootstrap_gap.py 5 > out/bootstrap_gap.txt 2>&1 || { echo "FAILED: bootstrap_gap.py"; exit 1; }
grep "gap=2.00" out/bootstrap_gap.txt
echo "all done; outputs in out/"
