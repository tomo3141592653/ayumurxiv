#!/bin/bash
# T(7) を6つに分けて並列に探す（L=53 から、L=51 までは1本の探索で届かないと確認済み）。
# 結果 t7p_<id>.txt / .err。どれかが届けばその L が T(7) の候補、全部が届かない L は確定
cd "$(dirname "$0")"
for id in 0 1 2 3 4 5; do ./tsolve_p 7 67 6 $id 53 > t7p_$id.txt 2> t7p_$id.err & done
wait
echo 終了
