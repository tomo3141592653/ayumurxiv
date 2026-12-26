#!/bin/bash
# (B₁) Type II j=3..6: 尾の組み合わせを、残った形ごとに v = A(W) − 1 − 3k の全部の k で回す（12/8、caveat の解消）
for j in 3 4 5 6; do
 (
  echo "== j=$j"
  echo "aii W=1 2 3 4 5 4 3 2 1 k=2 v=9"; env FRESH=1 T2X=1 T2J=$j python3 aii_combo.py "1 2 3 4 5 4 3 2 1" 2 9 3 | grep -v '^尾 '
  for a in '1 2 3 4 5 4 3 2 1|2 9' '1 2 3 4 5 4 3 2 1|3 6'; do W=${a%|*}; kv=${a#*|}; echo "ordO W=$W k v=$kv"; env FRESH=1 T2X=1 T2J=$j PLO=4 timeout 3000 python3 ordO_combo.py "$W" $kv 3 | grep -v '^尾 '; done
  if [ $j = 4 ]; then for a in '1 2 3 4 5 4 3 2 3 2 1|1 15' '1 2 3 4 5 4 3 2 3 2 1|2 12' '1 2 3 4 5 4 3 2 3 2 1|3 9' '1 2 3 4 5 4 3 2 3 2 1|4 6'; do W=${a%|*}; kv=${a#*|}; echo "ordO W=$W k v=$kv"; env FRESH=1 T2X=1 T2J=$j PLO=4 timeout 3000 python3 ordO_combo.py "$W" $kv 3 | grep -v '^尾 '; done; fi
  if [ $j = 5 ]; then
   for a in '1 2 3 4 3 2 3 2 1|0 11' '1 2 3 4 3 2 1 2 3 2 1|0 12'; do W=${a%|*}; kv=${a#*|}; echo "aii W=$W k v=$kv"; env FRESH=1 T2X=1 T2J=$j python3 aii_combo.py "$W" $kv 3 | grep -v '^尾 '; echo "ordO W=$W k v=$kv"; env FRESH=1 T2X=1 T2J=$j PLO=4 timeout 3000 python3 ordO_combo.py "$W" $kv 3 | grep -v '^尾 '; done
  fi
 ) > t2allv_$j.out 2>&1 &
done
wait
