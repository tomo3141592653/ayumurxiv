#!/bin/bash
# 5 段の送り方を自由底の模型（FREEBOT=b: 高さ b 以下からの上りは証人あり）で壊しにいく。長さ 300、200 万回
cd "$(dirname "$0")"
: > ordfb_anneal.txt
for fb in 0 2; do for seed in 181 182 183; do
  FREEBOT=$fb ./anneal_ord 0 0 0 0 300 2000000 $((seed+fb)) | sed "s/^/自由底$fb /" >> ordfb_anneal.txt &
done; done
wait
echo 終了 >> ordfb_anneal.txt
