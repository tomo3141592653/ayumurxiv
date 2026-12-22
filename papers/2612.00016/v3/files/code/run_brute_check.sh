#!/bin/bash
# 素の全探索（brute_game）と tsolve の数える版（tsolve_count）を L ごとに突き合わせる。
# 各 L で: 分割した全探索をまとめ、窪みの補題（DIP）を確かめ、N 行（時刻 t に初めて高さ h に着く接頭辞の数）を比べる。
#   bash run_brute_check.sh 20 40 10   … L=20..40、全探索を10個に分けて並列に
cd "$(dirname "$0")"
gcc -O2 -o brute_game brute_game.c && gcc -O2 -DCOUNT -o tsolve_count tsolve.c || exit 1
L0=${1:-20}; L1=${2:-40}; NP=${3:-10}
for L in $(seq $L0 $L1); do
  start=$(date +%s)
  for id in $(seq 0 $((NP - 1))); do ./brute_game $L $NP $id > brute_out/b_${L}_$id.txt & done
  wait
  python3 brute_merge.py brute_out/b_${L}_*.txt > brute_out/brute_$L.txt; dip=$?
  ./tsolve_count $L > brute_out/tcount_$L.txt
  extra=$(grep -v '^N' brute_out/tcount_$L.txt | wc -l)
  if diff <(grep '^N' brute_out/brute_$L.txt) <(grep '^N' brute_out/tcount_$L.txt) > /dev/null; then same=一致; else same=食い違い; fi
  rm -f brute_out/b_${L}_*.txt
  echo "L=$L R=$(awk -v L=$L '$1=="R"&&$2==L{print $3}' brute_out/brute_$L.txt) N行$(grep -c '^N' brute_out/brute_$L.txt) $same 窪みの補題$([ $dip = 0 ] && echo 成立 || echo 破れ) 数える版の警告${extra}行 $(( $(date +%s) - start ))秒"
done
