#!/bin/bash
# トークンの規則を壊す向きの焼きなまし。結果 tok_anneal.txt
cd "$(dirname "$0")"
for N in 40 70 110 160; do for bp in first last; do echo "$N 1 $bp"; done; done | xargs -P 4 -n 3 sh -c 'timeout 3000 /usr/bin/env python3 anneal_tok.py $0 20000 $1 $2' > tok_anneal.txt
echo 終了
