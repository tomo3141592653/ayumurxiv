#!/bin/bash
# なぞる検査を全部の組で走らせる。使い方: BIN=./hs_c9 ./check.sh [absm=17]。全部「切られた 0」なら合格（2分ほど）
cd "$(dirname "$0")"; B=${BIN:-./hs}; A=${1:-17}; export BCAP=${BCAP:-4}
printf '%s\n' "0,1,2 - g012.txt" "0 - g0.txt" "0,1 - g01.txt" "0,1,2 - g012_yg.txt" "0,1 - g01_yg.txt" "0,1,2 - g012_s6.txt" "0,1,2 -5 g012_F5.txt" "0 -5 g0_F5.txt" "-1,0,1 - gd3.txt" | xargs -P2 -L1 sh -c "echo \"\$2: \$($B guide \$0 \$1 0.3 $A < \$2)\""
