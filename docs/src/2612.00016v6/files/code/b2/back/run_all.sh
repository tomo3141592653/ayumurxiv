#!/bin/bash
# T_2 ∩ [x−6, y−1] − x の全部の置き方について back を回す。使い方: ./run_all.sh g K 出力ファイル [並列=3]
# x（差 0）は T_1 なので除く。x−6 が T_2 に入る場合と入らない場合は両方回す（下限に使う補題 TII は x−6 ∈ T_2 のときだけ成り立つ）。
# 1行に1つの Q の結果。終わりに集計。使う実行ファイルは環境変数 BIN（既定 ./back）
cd "$(dirname "$0")"; g=$1; K=$2; out=$3; P=${4:-3}
python3 - "$g" <<'PY' | xargs -P"$P" -I{} sh -c '${BIN:-./back} '"$g $K"' {} 0 1' > "$out"
import sys
from itertools import combinations
g=int(sys.argv[1]); H=[h for h in range(-6,g) if h!=0]
qs=[c for r in range(len(H)+1) for c in combinations(H,r)]
print("\n".join(",".join(map(str,c)) or "-" for c in qs))
PY
n=$(grep -c '^g=' "$out"); z=$(grep -c '生き残り 0 ' "$out"); echo "Q の置き方 $n、生き残り 0 のもの $z" | tee -a "$out"
