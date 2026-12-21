#!/bin/sh
# 基数ごとに定数で組んだ ptree2_<b> を作る（J,R は ptree2.c の既定の選び方と同じ）
cd "$(dirname "$0")"
gcc -O2 -march=native -fopenmp -o ptree2 ptree2.c
for b in 7 10 11 13 15 16 17; do
  set -- $(python3 -c "
b=$b; Q=1; J=0
while Q*b <= 1<<17: Q*=b; J+=1
P=1; R=0
while P*Q < 1<<62: P*=Q; R+=1
print(J, R, Q, P)")
  gcc -O2 -march=native -fopenmp -DBB=$b -DJJ=$1 -DRR=$2 -DQQ=$3ULL -DPP=$4ULL -o ptree2_$b ptree2.c
done
