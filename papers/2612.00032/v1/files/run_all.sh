#!/bin/bash
# Reproduces every number in the paper; writes output/*.txt. About 8 minutes with 4 cores, under 1 GB.
# usage: bash run_all.sh [python] [long]     (long: also the 3x3 box of sandwich_sets.py, about an hour)
P=${1:-python3}; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; mkdir -p output
r(){ o=$1; shift; $P "$@" > output/$o.txt 2>&1; echo "$o exit $?"; }
(
r torus_tube torus_tube.py
for L in "2 2 2" "2 2 3" "2 2 4" "2 3 3"; do r torus_enum_${L// /} torus_enum.py $L; done
r torus_two_couplings torus_two_couplings.py
) &
(
r torus_exact_222 torus_exact.py 2 2 2
r torus_exact_223 torus_exact.py 2 2 3
r torus_bound_222 torus_bound.py 2 2 2
r torus_bound_223 torus_bound.py 2 2 3
r transfer_222 transfer_222.py
) &
(
r sandwich_sets_2x2 sandwich_sets.py 2 2 1 1 all
r sandwich_sets_3x2 sandwich_sets.py 3 2 1 1 all
r sandwich_sets_2x2_h2 sandwich_sets.py 2 2 2 1 all
r sandwich_sets_3x3_top sandwich_sets.py 3 3 0 1 all
r sandwich_sets_2x2_top2 sandwich_sets.py 2 2 0 2 all
for b in "2 2 1 1" "2 2 2 1" "3 2 1 1" "2 2 0 2"; do r sandwich_tau_${b// /} sandwich_tau.py $b; done
r hole sandwich_sets.py 3 3 1 1 hole
r extra_checks extra_checks.py
) &
(
r sandwich_num_2x2 sandwich_num.py 2 2 1 1
r sandwich_num_2x2_top sandwich_num.py 2 2 0 2
r sandwich_num_3x2 sandwich_num.py 3 2 1 1
r sandwich_num_2x2_h2 sandwich_num.py 2 2 2 1
) &
wait
[ "$2" = long ] && r sandwich_sets_3x3 sandwich_sets.py 3 3 1 1
$P make_fig.py
echo done
