#!/bin/bash
cd "$(dirname "$0")"
: > anneal43c.txt
for job in "43 4" "43 6" "1 7" "43 8"; do
  for seed in 21 22; do
    ./anneal43 $job 800 1000000 $seed >> anneal43c.txt &
  done
done
wait
echo 終了 >> anneal43c.txt
