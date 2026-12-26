#!/bin/bash
# 語のなぞり: ./guide_all.sh 語の集まり 出力の頭 秒 [余分な引数]。6 つの前提を 3 本ずつ
prlimit --core=1:1 --pid $$; P=$1; O=$2; T=$3; shift 3
i=0; while read -r a; do i=$((i+1)); (timeout 70 ./ws guide $a $P bits=20 secs=$T seed=$i "$@" > $O$i || echo "戻り値 $?" >> $O$i) & [ $((i%3)) = 0 ] && wait; done <<'L'
-5 0,1 -
-5 -2,0,1 -1
-6 -2,0,1 -1
-7 -3,0,1 -1,-2
-5 0,1,2 -
-5 -2,-1,0,1 -
L
wait; tail -qn 2 $O? | cut -c1-280
