#!/bin/bash
# Q ごとの焼きなまし（3 並列）。使い方: ./run_anneal.sh 出力先 反復数 種の数 種の語のファイル [種の番号の始まり=1]
cd "$(dirname "$0")"; out=$1; N=$2; K=$3; S=$4; b=${5:-1}; mkdir -p "$out"
o=(-6 -5 -4 -3 -2 -1); qs=(- "${o[@]}"); for ((i=0;i<6;i++)); do for ((j=i+1;j<6;j++)); do qs+=("${o[i]},${o[j]}"); done; done; qs+=("*")
for k in $(seq $b $((b+K-1))); do for q in "${qs[@]}"; do printf '%s\0%s\0' "$q" "$k"; done; done |
 xargs -0 -n2 -P3 sh -c 'nice ./anneal_b1 "$1" $2 '"$N"' 4 260 '"$S"' > '"$out"'/"Q$1_$2.txt" 2>>'"$out"'/summary.txt' _
