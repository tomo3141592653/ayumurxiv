#!/bin/bash
# qs.txt の高さが T_2 に入る語を焼きなましで集める（なぞる検査の材料。値は小さくなくてよい）。使い方: anq.sh 反復 種の数
cd "$(dirname "$0")"; n=0; tot=$(($(wc -l < qs.txt)*$2)); for s in $(seq 3 $((2+$2))); do while read q; do ./anneal_q "$q" $s $1 8 600 seeds.txt > "an/q${q}_$s.txt" 2>/dev/null; n=$((n+1)); echo "$n/$tot $q $(tail -n1 "an/q${q}_$s.txt" | cut -d' ' -f1)"; done < qs.txt; done; echo 終わり
