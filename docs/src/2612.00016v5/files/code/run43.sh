#!/bin/bash
cd "$(dirname "$0")"
: > anneal43.txt
for k in 3 4 5 6 8; do
  for mode in 43 1; do
    for seed in 1 2; do
      ./anneal43 $mode $k 200 150000 $seed >> anneal43.txt &
    done
  done
  wait
done
echo 終了 >> anneal43.txt
