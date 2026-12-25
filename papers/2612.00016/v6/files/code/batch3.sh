#!/bin/bash
# 貪欲法（最も古い未使用の下り）が失敗する語を焼きなましで探す。結果 batch3.txt
cd "$(dirname "$0")"
for N in 20 30 40 60 80 120; do for s in 1 2 3 4; do echo "$N $s"; done; done \
 | xargs -P 6 -n 2 sh -c 'timeout 2400 /usr/bin/env python3 anneal_greedy.py $0 40000 $1' > batch3.txt
echo 終了
