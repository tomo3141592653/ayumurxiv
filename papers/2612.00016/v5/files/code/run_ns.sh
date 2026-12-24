#!/bin/bash
# V3 の送り手の人数の仮説を壊しにいく: D₀(h)=0 で 2 人以上（NSMODE=0）、D₀(h)≥1 で 3 人以上（NSMODE=1）。長さ 600、100 万回、各 3 本
cd "$(dirname "$0")"
: > ns_anneal.txt
for seed in 141 142 143; do (NSMODE=0 ./anneal_det3 0 0 0 0 600 1000000 $seed | sed 's/^/D0=0 /') >> ns_anneal.txt & done
for seed in 144 145 146; do (NSMODE=1 ./anneal_det3 0 0 0 0 600 1000000 $seed | sed 's/^/D0>=1 /') >> ns_anneal.txt & done
wait
echo 終了 >> ns_anneal.txt
