#!/bin/bash
# 規則 V3 を壊しにいく。長さ 600、100 万回、通常 4 本・重なり狙い 2 本
cd "$(dirname "$0")"
: > det3_anneal.txt
for seed in 111 112 113; do ./anneal_det3 0 0 0 0 600 1000000 $seed >> det3_anneal.txt & done
SEED_WORD="$(awk '{print $NF}' det2_break.txt | head -1)" ./anneal_det3 0 0 0 0 600 1000000 114 >> det3_anneal.txt &
for seed in 115 116; do OVERLAP=1 ./anneal_det3 0 0 0 0 600 1000000 $seed >> det3_anneal.txt & done
wait
echo 終了 >> det3_anneal.txt
