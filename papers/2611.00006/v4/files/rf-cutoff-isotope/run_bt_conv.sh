#!/bin/bash
# 査読3回目の分析の指摘: 大きな組で σ と時間刻みを半分にして、同じ種の4本と比べる（2026-11-19）
cd "$(dirname "$0")"
SUBS=1H,14N python band_trace.py 5 4 --nvec 4 --sigma 0.15 > bt_dn_f5t4_sig015.txt 2>&1
SUBS=1H,14N python band_trace.py 5 4 --nvec 4 --dtfac 2 > bt_dn_f5t4_dt05.txt 2>&1
