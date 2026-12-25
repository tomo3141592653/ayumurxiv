#!/bin/bash
# run_c14.sh は Q が 1 個の組に下限の種類 19 を渡していた（元の run_all.sh は 3。どれも健全だが節点数が元と変わる）。
# その 12 組を、元と同じ種類 3 で回し直す。出力 v5/rerun/c14_single/。run_c14.sh が終わってから走らせる。
cd "$(dirname "$0")/../../c/back"; O=../../v5/rerun/c14_single; mkdir -p "$O"
VER="./hs_h1 $(sha256sum < ./hs_h1 | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"
for h in -6 -5 -4 -3 -2 -1; do for o in 1 2; do
  f="$O/Q${h}_o${o}.txt"; grep -q '^REQ' "$f" 2>/dev/null && continue
  while t=$((10#$(date +%H%M))); [ $t -ge 220 ] && [ $t -lt 330 ]; do sleep 60; done
  { echo "版 $VER"; nice timeout 9000 ./hs_h1 0,1,2 - 14 "$h" "$o" 2 3 14 v; } > "$f" 2>&1
done; done
