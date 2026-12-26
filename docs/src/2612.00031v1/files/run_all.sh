#!/bin/bash
# Re-run all computations of the paper (s = 399/100, eps = 1/1000). About 3 hours on one core; the n = 8 second pass dominates.
set -e
g++ -O3 -std=c++17 -o full_enum2 full_enum2.cpp
g++ -O2 -std=c++17 -o lcount lcount.cpp
./full_enum2 8 256 | cmp - classes/n8_cap256.txt && echo "n=8 list reproduced"
./full_enum2 2 11 | cmp - classes/n2_cap11.txt && echo "n=2 list reproduced"
for spec in "4 16" "5 32" "6 64" "7 128" "8 256"; do set -- $spec
  ./lcount $1 $2 c > /tmp/lc.txt; python3 orbits.py classes/n$1_cap$2.txt --conn > /tmp/or.txt; cmp /tmp/lc.txt /tmp/or.txt && echo "n=$1 counts agree"
done
python3 recheck_n2.py classes/n2_cap11.txt 399/100 1/1000
for spec in "4 16" "5 32" "6 64" "7 128" "8 256"; do set -- $spec
  python3 recheck7.py classes/n$1_cap$2.txt 399/100 1/1000 gtable_s399_100.json --stop 0.005 --nosearch --out p1_n$1.tsv
  python3 pass2.py classes/n$1_cap$2.txt 399/100 1/1000 gtable_s399_100.json p1_n$1.tsv --out p2_n$1.tsv
  python3 verify_certs.py classes/n$1_cap$2.txt 399/100 1/1000 p1_n$1.tsv p2_n$1.tsv
done
# check the stored certificates directly (minutes):
for spec in "4 16" "5 32" "6 64" "7 128" "8 256"; do set -- $spec
  python3 verify_certs.py classes/n$1_cap$2.txt 399/100 1/1000 output/cert_n$1.tsv
done
python3 check_rect.py classes/n8_cap256.txt
