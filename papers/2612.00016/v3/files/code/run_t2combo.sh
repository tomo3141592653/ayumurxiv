#!/bin/bash
# Type II（j=3..6）で、Type II なしのとき尾の列挙で閉じた形を回し直す
for j in 3 4 5 6; do
 (
  echo "== j=$j aii"
  env FRESH=1 T2X=1 T2J=$j python3 aii_combo.py "1 2 3 4 5 4 3 2 1" 1 12 2 | grep -v '^尾 '
  env FRESH=1 T2X=1 T2J=$j python3 aii_combo.py "1 2 1 2 3 4 3 2 1" 0 9 3 | grep -v '^尾 '
  for k in 0 1; do echo "fx aii k=$k"; env FRESH=1 T2X=1 T2J=$j TAILS=tails_aii_gen python3 fx_combo.py "1 2 3 4 5 4 3 2 1" $k $((15-3*k)) 2 2; done
  for k in 0 1 2 3; do echo "fx ordO k=$k"; env FRESH=1 T2X=1 T2J=$j TAILS=tails_ordO_gen python3 fx_combo.py "1 2 3 4 5 4 3 2 1" $k $((15-3*k)) 2 2; done
 ) > t2combo_$j.out 2>&1 &
done
wait
