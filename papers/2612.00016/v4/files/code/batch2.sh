#!/bin/bash
# 規則 W と AB で、1対1の割り当てが破れる語を焼きなましで探す。結果 batch2.txt
cd "$(dirname "$0")"
for r in W AB; do for N in 24 32 48; do for s in 1 2 3; do echo "$N $s $r"; done; done; done \
 | xargs -P 6 -n 3 sh -c 'timeout 1500 /usr/bin/env python3 anneal_hall.py $0 30000 $1 $2' > batch2.txt
echo 終了
