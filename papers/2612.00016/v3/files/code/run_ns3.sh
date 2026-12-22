#!/bin/bash
# V3: 送り手 3 人以上の高さでの（受け取り − 容量）を最大にする。3 本は既定の種、3 本は 3 人の例から
cd "$(dirname "$0")"
: > ns3_anneal.txt
for seed in 151 152 153; do NSMODE=3 ./anneal_det3 0 0 0 0 600 1000000 $seed >> ns3_anneal.txt & done
for seed in 154 155 156; do SEED_WORD="$(sed -n 2p ns_words.txt)" NSMODE=3 ./anneal_det3 0 0 0 0 600 1000000 $seed >> ns3_anneal.txt & done
wait
echo 終了 >> ns3_anneal.txt
