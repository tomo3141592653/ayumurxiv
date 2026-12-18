#!/bin/sh
# 類0の子の平均の 1 からのずれを、基数と桁数ごとに測る（仮数は対数一様）。結果は out/mc_sweep.txt
cd "$(dirname "$0")"
for d in 20 40 80 160 320 640; do
  for b in 7 10 17 11 13 6 9 3; do
    T=$((400000 * 20 / d)); [ $T -lt 100000 ] && T=100000
    [ $d -ge 320 ] && T=200000
    OMP_NUM_THREADS=2 ./mc $b 0 $d $T $((b*1000+d)) 1 >> out/mc_sweep.txt
  done
done
