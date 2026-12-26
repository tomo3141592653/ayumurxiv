#!/bin/bash
# 値（最初に道が出る k）が、忘れ方の種類・raw・表の大きさで変わらないか
# 使い方: cmp_kinds.sh "LO REQ FORB" K "Q1 Q2 ..." 
A="$1"; K=$2; QS="$3"
for q in $QS; do for o in 1 2; do
  line="[$A] Q=$q 順$o:"
  for v in "kinds=7" "kinds=1" "kinds=3" "kinds=5" "kinds=7 raw" "kinds=7 bits=12"; do
    r=$(timeout 40 ${WS:-./ws} $A $q $o $K bits=22 $v 2>&1 | head -1 | grep -oE "値=[0-9]+|下限 [0-9]+ 以上|止まった.*|時間切れ")
    line="$line | ${r:-TO}"
  done; echo "$line"
done; done
