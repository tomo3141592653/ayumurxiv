#!/bin/bash
# A∪B の割り当てが破れ、長さ16の核を含まない語を長さ 23〜32 で探す。結果 abmin_<n>.txt
cd "$(dirname "$0")"
for n in 23 24 25 26 27 28 29 30 31 32; do echo $n; done | xargs -P 4 -n 1 sh -c './abmin $0 > abmin_$0.txt'
echo 終了
