#!/bin/bash
cd "$(dirname "$0")"
: > anneal43b.txt
for job in "1 5" "43 4"; do
  for seed in 11 12 13 14; do
    ./anneal43 $job 400 1000000 $seed >> anneal43b.txt &
  done
  wait
done
echo 終了 >> anneal43b.txt
