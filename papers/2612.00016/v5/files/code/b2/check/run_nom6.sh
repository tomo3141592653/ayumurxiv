#!/bin/bash
# −6 を入れない Q（64 通り）を K=8 で1本ずつ
cd "$(dirname "$0")"
python3 - <<'P' | while read q; do ./wide 2 8 "$q" 3; done > nom6.out
from itertools import combinations
H=[-5,-4,-3,-2,-1,1]
print("\n".join(",".join(map(str,c)) or "-" for r in range(7) for c in combinations(H,r)))
P
echo done >> nom6.out
