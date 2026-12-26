#!/bin/bash
# (C) ≥ 14 の回し直し（2026-12-25、ひろいあるき）。c/back/all14h で最後まで走った 124 組を、同じ実行ファイル hs_h1 で 1 本ずつ（表 2GB）回す。
# 分けて回した 4 組（c/back/split14h・split14hb）は回さない。出力 v5/rerun/c14/。2:20〜3:30 は新しく始めない。
cd "$(dirname "$0")/../../c/back"; O=../../v5/rerun/c14; mkdir -p "$O"
VER="./hs_h1 $(sha256sum < ./hs_h1 | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"
for src in $(ls -S all14h/*.txt | tac); do
  grep -q '^REQ' "$src" || continue
  b=$(basename "$src" .txt); Q=${b#Q}; Q=${Q%_o*}; o=${b##*_o}; f="$O/$b.txt"
  grep -q '^REQ' "$f" 2>/dev/null && continue
  while t=$((10#$(date +%H%M))); [ $t -ge 220 ] && [ $t -lt 330 ]; do sleep 60; done
  q=${Q//[^,]/}; a=19; [ ${#q} -ge 2 ] && a=17; [ "$Q" = "-" ] && a=3
  { echo "版 $VER"; nice timeout 9000 ./hs_h1 0,1,2 - 14 "$Q" "$o" 2 $a 14 v; } > "$f" 2>&1
done
