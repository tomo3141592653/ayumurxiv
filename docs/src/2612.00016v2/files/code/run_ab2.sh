#!/bin/bash
# A∪B の比を長い語で焼きなまし（長さ 30・40・60、種 2 つ、各 2 万回）。結果 ab_anneal.txt
cd "$(dirname "$0")"
for N in 30 40 60; do for s in 1 2; do echo "$N $s"; done; done | xargs -P 6 -n 2 sh -c 'uv run --no-project --with scipy --with numpy python anneal_ab.py $0 20000 $1' > ab_anneal.txt 2>&1
echo 終了
