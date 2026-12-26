#!/bin/bash
# Runs all checks of the paper and writes the output to out/. Usage: bash run_all.sh   (about 12 minutes)
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-2} OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-2}
PY=${PYTHON:-python3}
mkdir -p out
for s in ${*:-oneloop noncompact cone review_checks verify_paper review2_u1 interacting review_mmi review_mmi2 review_ng_exact review_ng u1_three review_nc verify_review uniform_charge3 mmi_partial independent_check charge_q}; do
  echo "== $s.py"; a=""; [ $s = uniform_charge3 ] && a="--large"
  $PY $s.py $a > out/$s.txt 2>&1 || { echo "FAILED: $s.py (see out/$s.txt)"; exit 1; }
  tail -n 2 out/$s.txt
done
echo "all done; outputs in out/"
