#!/bin/bash
# 焼きなましで W−D の最大を探す（長さ 100〜1000、種 8 つ、各 2000 万回）。結果 batch1.txt
cd "$(dirname "$0")"
for N in 100 200 500 1000; do
  for s in 1 2 3 4 5 6 7 8; do echo "$N $s"; done
done | xargs -P 6 -n 2 sh -c './anneal $0 20000000 $1 1.0' > batch1.txt
echo 終了
