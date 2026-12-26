#!/bin/bash
# Q ごとの焼きなまし。3 並列。使い方: ./run_anneal.sh 出力先 反復数 種の数 [種の語のファイル]
cd "$(dirname "$0")"; out=$1; N=$2; K=$3; S=$4; mkdir -p "$out"
qs=(- -6 -5 -4 -3 -2 -1 1)
o=(-6 -5 -4 -3 -2 -1 1); for ((i=0;i<7;i++)); do for ((j=i+1;j<7;j++)); do qs+=("${o[i]},${o[j]}"); done; done
qs+=("*")
for q in "${qs[@]}"; do for k in $(seq 1 $K); do printf '%s\0%s\0' "$q" "$k"; done; done |
 xargs -0 -n2 -P3 sh -c './anneal_b2 "$1" $2 '"$N"' 4 260 '"$S"' > '"$out"'/"Q$1_$2.txt" 2>>'"$out"'/summary.txt' _
