#!/bin/bash
# 帯より上（85–110 MHz）の 2H+15N の強さ。端が二つの幅の和で伸びるかを大きな組で見る（2026-11-19）
# 引数: 先に終わるのを待つプロセスの番号（run_bt_conv.sh）
cd "$(dirname "$0")"
if [ -n "$1" ]; then while kill -0 "$1" 2>/dev/null; do sleep 30; done; fi
SUBS=1H,14N python band_trace.py 5 4 --nvec 4 --lo 85 --hi 110 > bt_dn_f5t4_85_110.txt 2>&1
SUBS=1H,14N python band_trace.py 6 4 --nvec 4 --lo 85 --hi 110 > bt_dn_f6t4_85_110.txt 2>&1
