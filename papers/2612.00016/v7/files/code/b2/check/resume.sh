#!/bin/bash
# nom6.out にまだ無い Q（−6 なし）だけ続ける
cd "$(dirname "$0")"; sed -i '/^done/d' nom6.out
python3 - <<'P' | while read q; do grep -qF " Q=$q 節点" nom6.out || ./wide 2 8 "$q" 3 >> nom6.out; done
from itertools import combinations
H=[-5,-4,-3,-2,-1,1]
print("\n".join(",".join(map(str,c)) or "-" for r in range(7) for c in combinations(H,r)))
P
echo done >> nom6.out
