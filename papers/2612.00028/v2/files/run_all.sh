#!/bin/bash
# Reproduces every number in the paper; output/*.txt. About 6 minutes with 4 cores, under 3 GB. usage: bash run_all.sh [python]
P=${1:-python3}; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; mkdir -p output
r(){ o=$1; shift; $P "$@" > output/$o.txt 2>&1; echo "$o exit $?"; }
a(){ o=$1; shift; $P "$@" >> output/$o.txt 2>&1 || echo "$o FAILED: $*"; }   # several runs into one file
( r walk_example walk_example.py; r walk_example_exact walk_example.py exact; r moebius moebius.py; r closed_4d closed_4d.py; r torus_count torus_count.py; r lift_check lift_check.py; r three three.py; r brute brute.py; r iso_strip iso_strip.py; r strong_coupling strong_coupling.py; r charge2_4d charge2_4d.py; r weak_coupling weak_coupling.py; r weak_coupling_plane weak_coupling.py plane; r closed_min_3d closed_min_3d.py; r negative_ratio negative_ratio.py
  g++ -O2 -std=c++17 -o closed_min_4d closed_min_4d.cpp && rm -f output/closed_min_4d.txt && for b in '1 1 1 1' '2 1 1 1' '3 1 1 1' '4 1 1 1' '5 1 1 1' '2 2 1 1' '3 2 1 1' '4 2 1 1' '3 3 1 1' '2 2 2 1' '3 2 2 1' '2 2 2 2'; do ./closed_min_4d $b >> output/closed_min_4d.txt; done ) &
( r iso_z4 iso_z4.py 3 1 5,20,22,23,30,40; r iso_z6_q3 iso_z6.py 5,12,20,30 5 3; r potts_z4 potts_z4.py 22,30,40 1/5 1/2 9/10 99/100 1; r iso_z6_q2 iso_z6.py 5,12,20,30 5 2 ) &
wait
for g in 1x3 1x4 2x2 2x3; do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 r search_small_$g search_small.py $g & done; wait
# Section 5: narrow strips with free boundary (exact integers), charge N/2 in Z_6 (floating point)
rm -f output/narrow_exact.txt output/fkg.txt output/z6_rstar.txt output/z6_iso_long.txt output/z6_iso_seam.txt output/z6_iso_all.txt
(
a narrow_exact exact.py 4 1 2 3 40 0101+1 1011+2 9          # Z_4 charge 1, isotropic, 44x2, four simple loops
a narrow_exact exact.py 4 2 2 3 40 0101+1 1011+2 9          # same regions, charge 2
a narrow_exact exact.py 6 3 2 3 40 101111+4 000000+5 8/27 2/3   # Z_6 charge 3, plane weakened to r=1/3, 46x2
a narrow_exact exact.py 6 3 2 3 40 101111+4 000000+5 8/27       # same regions, isotropic
for x in "6 1 3 2" "6 2 2 1" "6 2 2 2" "6 2 2 4" "2 2 2 1" "2 2 2 0.3" "4 2 2 0.5" "4 2 2 2"; do a fkg fkg_check.py $x; done
a z6_rstar rstar2.py 6 3 1 -1 3 1.5,2,2.5,3
for k in 1 2 3 4; do a z6_rstar rstar2.py 6 3 2 -1 $k 1,1.8,2.2,2.4,2.8,3.6; done
for k in 1 2; do a z6_rstar rstar2.py 6 3 3 -1 $k 2.2,2.6,2.9,3,3.4; done
a z6_rstar rstar2.py 6 3 3 -1 3 2.6,2.7,2.8,2.9
) &
(
for m in 3 2 1 0; do a z6_iso_long long.py 6 3 2 $m 3 1 12 0.8,1,1.5,2,2.5,3,4,5,6.5,9; done
for m in 7 6 5 4 3 2 1 0; do a z6_iso_long long.py 6 3 3 $m 2 1 10 0.8,1.4,2,2.6,3.2,4,5; done
a z6_iso_seam asym2.py 6 3 2 2 1 0.8,1,1.5,2,2.5,3,4,5,6.5
a z6_iso_seam asym2.py 6 3 3 1 1 0.8,1.4,2,2.6,3.2,4,5
) &
(
for g in "5 2" "6 2" "4 3"; do a z6_iso_all col.py 6 3 $g 1 0.7,1.5,2.5,3.5,4.5; done
a z6_iso_all col.py 6 3 5 3 1 1,2,3
) &
wait; r z6_certify_ly2 certify_long.py 2      # integer check of the 40 smallest values for width two; reads output/z6_iso_long.txt
echo "section 5 runs done"
