#!/bin/bash
# 重なり（送り手 2 人以上の高さ）での（受け取り−容量）を最大にする。run_det.sh の後に回す
cd "$(dirname "$0")"
while ! grep -q 終了 det_anneal.txt 2>/dev/null; do sleep 20; done
: > ov_anneal.txt
for seed in 91 92 93 94 95 96; do OVERLAP=1 ./anneal_det 0 0 0 0 400 1000000 $seed >> ov_anneal.txt & done
wait
echo 終了 >> ov_anneal.txt
