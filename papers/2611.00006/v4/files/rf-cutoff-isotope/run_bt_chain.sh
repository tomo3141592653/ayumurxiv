#!/bin/bash
# band_trace.py の大きな組を順に回す（2026-11-19）。前の天然 FAD5·Trp4 が終わるのを待ってから始める。
cd "$(dirname "$0")"
while pgrep -f '[b]and_trace.py 5 4' >/dev/null; do sleep 30; done
SUBS=1H,14N python band_trace.py 6 4 --nvec 8 > bt_dn_f6t4.txt 2>&1
SUBS=none   python band_trace.py 6 4 --nvec 4 > bt_nat_f6t4.txt 2>&1
