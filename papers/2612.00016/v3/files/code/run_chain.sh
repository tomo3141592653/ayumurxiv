#!/bin/bash
cd "$(dirname "$0")"
for N in 40 60 90; do for bp in first last; do echo "$N 1 $bp"; done; done | xargs -P 6 -n 3 sh -c 'timeout 2400 /usr/bin/env python3 anneal_chain.py $0 15000 $1 $2' > chain_anneal.txt
echo 終了
