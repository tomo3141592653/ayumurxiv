#!/bin/bash
# b1/back/run_all.sh と同じ段取りを、EX（必ず T_1 に入る高さ）つきで。使い方: EX=-3 ./run_ex.sh K 出力 [並列=2]
{ cd "$(dirname "$0")"; export K=$1 out=$2 BIN=./back1ex EX; P=${3:-2}; touch "$out"
python3 plan_ex.py 1 | xargs -r -P"$P" -L1 sh -c 'nice timeout ${TL:-1500} $BIN X $K $0 0 1 >> "$out"'
python3 plan_ex.py 2 | xargs -r -P"$P" -L1 sh -c 'BIN=$BIN ./sq_ex.sh $K $0 >> "$out"'
python3 plan_ex.py 3 | xargs -r -P"$P" -L1 sh -c 'nice timeout ${TL:-1500} $BIN $0 $K $1 0 1 $2 >> "$out"'
echo "EX=$EX $(python3 plan_ex.py 4)" | tee -a "$out"; exit; }
