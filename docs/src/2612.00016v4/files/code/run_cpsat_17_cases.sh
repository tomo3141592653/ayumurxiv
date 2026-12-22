#!/bin/sh
# 長い打ち切り（PAD=F+10）で F=40 を解き直し、F=44 は「最後の下りの時刻 334..337」で場合分けする
cd "$(dirname "$0")/.."
for F in 30 36 40; do
  WORKERS=8 uv run python code/direct_cpsat_17.py run $F 16 3000 > code/direct_cpsat_17_F${F}_UB16_pad.out 2>&1
done
for L in 334 335 336 337; do
  F=$((L - 293))
  WORKERS=8 uv run python code/direct_cpsat_17.py run $F 16 3000 $L > code/direct_cpsat_17_F44_L${L}.out 2>&1
done
