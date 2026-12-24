#!/bin/bash
# 下限の種類の比べ: 小さい目標で節点の数を測る（0.5GB、1本ずつ）。結果は modes.txt（D3 の形: REQ=-1,0,1）
cd "$(dirname "$0")"; : > modes.txt
while read q K; do for a in 1 3 19 17; do r=$(timeout 40 nice ./hs_e3 -1,0,1 - $K $q 1 0.5 $a $K | tail -1 | grep -oE '節点 [0-9]+|[0-9]+秒' | tr '\n' ' '); echo "Q=$q K=$K absm=$a ${r:-60秒で終わらず}" >> modes.txt; done; done <<'Q'
- 12
-2 12
-6,-2 11
-5,-3 11
-4,-3 11
-3,-2 11
-6,-5,-4 10
-5,-4,-2 10
-4,-3,-2 10
-6,-5,-4,-3,-2 10
Q
