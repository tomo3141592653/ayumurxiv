#!/bin/bash
# 規則 V3 を長さ 1000・300 万回で壊しにいく（通常 4 本、重なり狙い 2 本）
cd "$(dirname "$0")"
: > det3b_anneal.txt
for seed in 121 122 123 124; do ./anneal_det3 0 0 0 0 1000 3000000 $seed >> det3b_anneal.txt & done
for seed in 125 126; do OVERLAP=1 ./anneal_det3 0 0 0 0 1000 3000000 $seed >> det3b_anneal.txt & done
wait
echo 終了 >> det3b_anneal.txt
