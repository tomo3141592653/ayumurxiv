#!/bin/bash
# L43 に必要な k を最大にする（長さ 1000、300 万回）。4 本は既定の種、2 本は L1 を k=7 まで押し上げた語から始める
cd "$(dirname "$0")"
: > anneal43d.txt
for seed in 41 42 43 44; do ./anneal43k 143 0 1000 3000000 $seed | sed 's/ k=[0-9]*//' >> anneal43d.txt & done
for seed in 45 46; do SEED_WORD=$(cat l1k7_word.txt) ./anneal43k 143 0 1000 3000000 $seed | sed 's/ k=[0-9]*//' >> anneal43d.txt & done
wait
echo 終了 >> anneal43d.txt
