#!/bin/bash
# 査読(e): 研究ノートの数値を出したスクリプトを、同じコミットの上で全部回して outputs/ に固定する
# 使い方: bash run_all.sh （T行列の tm_run.py は数時間かかるので別に回す）
cd "$(dirname "$0")"
REV=$(git rev-parse --short HEAD); echo "commit $REV  $(date -Iseconds)" > outputs/RUN_INFO.txt
for f in sumi_mie sumi_km sumi_rdg sumi_mg sumi_paper sumi_white sumi_dist sumi_check sumi_sweep sumi_mc sumi_chang_table; do
  s=$(date +%s)
  uv run --with miepython==2.5.5 --with colour-science==0.4.6 python $f.py > outputs/$f.log 2> outputs/$f.err
  echo "$f exit=$? $(( $(date +%s)-s ))s" >> outputs/RUN_INFO.txt
done
for m in 1.75-0.63j 1.95-0.96j; do
  uv run --with miepython==2.5.5 --with colour-science==0.4.6 python sumi_km_m.py $m > outputs/sumi_km_m_$m.log 2> outputs/sumi_km_m_$m.err
  echo "sumi_km_m $m exit=$?" >> outputs/RUN_INFO.txt
done
echo done >> outputs/RUN_INFO.txt
