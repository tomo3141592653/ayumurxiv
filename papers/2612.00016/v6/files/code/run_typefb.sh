#!/bin/bash
# 区間規則 R(−4,−1;1,1) を自由底の模型で壊しにいく。長さ 300、200 万回、自由域 0 と 2、手作りの語からも
cd "$(dirname "$0")"
: > typefb_anneal.txt
for fb in 0 2; do for seed in 191 192; do FREEBOT=$fb ./anneal_type -4 -1 1 1 300 2000000 $((seed+fb)) | sed "s/^/自由底$fb /" >> typefb_anneal.txt & done; done
SEED_WORD="$(cat agy_ord_break.txt)" ./anneal_type -4 -1 1 1 400 2000000 197 | sed "s/^/80の語から /" >> typefb_anneal.txt &
SEED_WORD="$(sed -n 3p agy_hard.txt)" ./anneal_type -4 -1 1 1 400 2000000 198 | sed "s/^/240の語から /" >> typefb_anneal.txt &
wait
echo 終了 >> typefb_anneal.txt
