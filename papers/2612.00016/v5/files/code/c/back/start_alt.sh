#!/bin/bash
# (C) 14 の重い組を別の下限の種類と小さい記憶で並べて試す（本線は 2GB で1本、こちらは 0.8GB）
cd "$(dirname "$0")"
VER="./hs_e3 $(sha256sum < ./hs_e3 | cut -c1-16) $(cat hs.cpp hier.h canon2.h chain.h common2.h | sha256sum | cut -c1-16)"
f=alt14/Q-5,-3_o1_a17.txt; { echo "版 $VER"; nice timeout 7200 ./hs_e3 0,1,2 - 14 -5,-3 1 0.8 17 14 v; } > "$f" 2>&1
