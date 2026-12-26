#!/bin/bash
# Reproduces every statement of the paper. Output in output/*.txt.
# Needs python >= 3.10 with python-flint and numpy:   bash run_all.sh "python3" [sections]
# or with uv (default):                               bash run_all.sh
# Sections (default: all but big and wide): horizontal vertical removed weak allr cross big wide
#   big  = boxes that need 2-3 GB of memory (3x2 and 6x1 cells with 3 layers)
#   wide = 6x2 cells with one layer (about four and a half hours)
cd "$(dirname "$0")"; mkdir -p output
P=${1:-uv run --no-project --with python-flint --with numpy python}
S=${2:-horizontal vertical removed weak allr cross}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run(){ o=$1; shift; /usr/bin/time -f "    [%e s, %M kB]" $P "$@" >> output/$o.txt 2>&1 || echo "FAILED: $*" | tee -a output/$o.txt; }
for s in $S; do case $s in
horizontal) rm -f output/isotropic_horizontal.txt
  for a in "2 1 1" "3 1 1" "4 1 1" "5 1 1" "6 1 1" "7 1 1" "8 1 1" "2 2 1" "3 2 1" "4 2 1" "5 2 1" \
           "2 1 2" "3 1 2" "4 1 2" "5 1 2" "6 1 2" "7 1 2" "8 1 2"; do run isotropic_horizontal horizontal.py $a; done;;
vertical) rm -f output/isotropic_vertical.txt
  for a in "2 1 1" "3 1 1" "4 1 1" "5 1 1" "6 1 1" "2 2 1" "3 2 1" "2 1 2" "3 1 2" "4 1 2" "5 1 2" "2 2 2" "3 2 2" \
           "2 1 3" "3 1 3" "4 1 3" "5 1 3" "2 2 3" "2 1 4" "3 1 4" "4 1 4" "5 1 4" "2 2 4" \
           "2 1 6" "3 1 6" "4 1 6" "2 2 6" "2 1 8"; do run isotropic_vertical vertical.py $a; done;;
big) rm -f output/isotropic_big.txt
  for a in "3 2 3" "6 1 3"; do run isotropic_big vertical.py $a; done;;
removed) rm -f output/plane_removed.txt
  for a in "2 1 1" "3 1 1" "4 1 1" "5 1 1" "2 2 1" "3 2 1" "4 1 2" "5 1 2" "2 2 2" "4 1 3" "4 1 4" "4 1 6"; do run plane_removed vertical.py $a 0; done;;
weak) rm -f output/plane_weak.txt
  for a in "4 1 1 1/32" "4 1 1 1/16" "4 1 1 1/8" "4 1 1 1/4" "4 1 1 1/2" "3 2 1 1/8" "3 2 1 1/4" "3 2 1 1/2"; do run plane_weak horizontal.py $a; done;;
allr) rm -f output/all_r.txt
  for a in "2 1 1" "3 1 1" "2 2 1" "4 1 8"; do run all_r all_r.py $a; done;;
wide) rm -f output/isotropic_wide.txt; run isotropic_wide horizontal.py 6 2 1;;
cross) rm -f output/crosscheck.txt output/values.txt output/check_orders.txt output/brute_modp.txt output/test_cert.txt
  run crosscheck crosscheck.py; run values values.py; run check_orders check_orders.py
  for a in "4 1" "4 1 0" "2 2" "2 2 0"; do run brute_modp brute_modp.py $a; done
  run test_cert test_cert.py;;
esac; done
