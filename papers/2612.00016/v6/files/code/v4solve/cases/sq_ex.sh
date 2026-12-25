#!/bin/bash
# s_Q を測る（x−1 ∉ Q）: X を (S) の 3 なしで K = 4, 5, … と回し、生き残り 0 の間続ける。使い方: ./sq1.sh K Q → 結果の行をそのまま出す
for ((k=4;k<$1;k++)); do r=$(nice timeout 900 ${BIN:-./back1} X $k "$2" 1 0 | tail -1); echo "$r" | sed 's/^X/s/'; case "$r" in *"生き残り 0 "*) ;; *) echo "s K=$k Q=$2 終わり"; break;; esac; done
