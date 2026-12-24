#!/bin/bash
# 重い組で目標を 1 から上げて、K ごとの時間を見る（証明ではなく、どこで重くなるかの下見）。出力 prof14/
cd "$(dirname "$0")"; mkdir -p prof14
nice timeout 3600 ./hs_e3 0,1,2,-4 -2 14 -5,-3 1 0.8 19 1 v > prof14/Q-5,-3_o1_R-4_F-2.txt 2>&1
