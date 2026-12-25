#!/bin/bash
# LOW=5 で和9前後の種を作り、LOW=6 で下げる。使い方: an.sh 番号の始め 終わり 反復
for s in $(seq $1 $2); do LOW=5 ./anneal_q '*' $s $3 5 600 seeds.txt > an/a5_$s.txt 2>/dev/null
 LOW=6 ./anneal_q '*' $s $3 5 600 seeds.txt > an/a6_$s.txt 2>/dev/null; done
