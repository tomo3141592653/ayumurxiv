#!/usr/bin/env bash
# 論文の下書き（paper_draft.md）の現行結果の表 6 行 × 寸法の誤差 3 通りを作り直す。
# 1 本あたり 100 試行で数分かかる。出力は ../out_<日付>/ に置き、最後に「2羽以上」の数を表の形で並べる。
#   bash code/run_tables.sh            # 全部（18 本）
#   bash code/run_tables.sh 0.05       # 寸法の誤差 5% だけ
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-../../../../.venv/bin/python}"
SDS="${1:-0.02 0.05 0.07}"
OUT="../out_$(date +%Y%m%d)"; mkdir -p "$OUT"
for SD in $SDS; do
  for SRC in ref mean boot; do
    EMP_SOURCE=dryad_$SRC METRIC=geo_strict "$PY" unify_joint.py 100 0 "$SD" > "$OUT/strict_${SRC}_sd${SD}.txt"
    EMP_SOURCE=dryad_$SRC METRIC=crown      "$PY" unify_joint.py 100 0 "$SD" > "$OUT/crown_${SRC}_sd${SD}.txt"
  done
done
echo "指標 実測 寸法の誤差 → 100試行中、2個体以上が線以下になった試行の数"
for f in "$OUT"/*.txt; do
  echo "$(basename "$f" .txt): $(grep '100試行' "$f" | tail -1 | grep -o '2羽以上 [0-9]*件')"
done
