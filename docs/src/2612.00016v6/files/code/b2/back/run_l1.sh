#!/bin/bash
# x−1 ∈ T_1 の場合の (B_2)。Q ⊆ {−6,−5,−4,−3,−2,1} の 64 通り。使い方: ./run_l1.sh K 出力 並列 [先に終わるのを待つ PID]
export BIN; cd "$(dirname "$0")"; K=$1; out=$2; P=$3; [ -n "$4" ] && tail --pid="$4" -f /dev/null
python3 - <<'PY' | L1=1 xargs -P"$P" -I{} sh -c '${BIN:-./back_v3} 2 '"$K"' {} 0 1' > "$out"
from itertools import combinations
H=[-6,-5,-4,-3,-2,1]
print("\n".join(",".join(map(str,c)) or "-" for r in range(7) for c in combinations(H,r)))
PY
n=$(grep -c 'g=2' "$out"); z=$(grep -c '生き残り 0 ' "$out"); echo "Q の置き方 $n、生き残り 0 のもの $z" | tee -a "$out"
