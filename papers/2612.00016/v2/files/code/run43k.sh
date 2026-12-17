#!/bin/bash
# 局所版が成り立つのに必要な最小の k を最大にする語を探す（得点 = 100·k + (k−1 での破れ幅)）
cd "$(dirname "$0")"
: > anneal43k.txt
for mode in 101 143; do
  for seed in 31 32 33 34; do
    ./anneal43k $mode 0 600 1000000 $seed | sed 's/ k=[0-9]*//' >> anneal43k.txt &
  done
done
wait
echo 終了 >> anneal43k.txt
