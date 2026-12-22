#!/bin/bash
# 決定的な送り方（detrule.py と同じ）を壊しにいく。長さ 600、100 万回、種 4 本＋長さ 40 の語と衝突の語から 1 本ずつ
cd "$(dirname "$0")"
: > det_anneal.txt
for seed in 81 82 83 84; do ./anneal_det 0 0 0 0 600 1000000 $seed >> det_anneal.txt & done
SEED_WORD="-+-+-+-+-+-++---+++-++--++-+++--++++-+++" ./anneal_det 0 0 0 0 600 1000000 85 >> det_anneal.txt &
SEED_WORD="$(head -1 collide_words.txt)" ./anneal_det 0 0 0 0 600 1000000 86 >> det_anneal.txt &
wait
echo 終了 >> det_anneal.txt
