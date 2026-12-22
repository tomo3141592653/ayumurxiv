#!/bin/bash
for j in 3 4 5 6; do
 (
  echo "== j=$j ordO"
  for a in '1 2 3 4 3 2 1|0 8' '1 2 1 2 3 4 3 2 1|0 9' '1 2 3 4 5 4 3 2 1|1 12'; do
   W=${a%|*}; kv=${a#*|}; echo "W=$W k v=$kv"
   env FRESH=1 T2X=1 T2J=$j PLO=4 timeout 3000 python3 ordO_combo.py "$W" $kv 3 | grep -v '^尾 '
  done
 ) > t2ordO_$j.out 2>&1 &
done
wait
