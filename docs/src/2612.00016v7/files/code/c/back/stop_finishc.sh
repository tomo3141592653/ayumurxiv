#!/bin/bash
# 12/24 13:5x。{−5,−4,−3} 順2 が split14h:split14hb で覆えたら、finish_h1c.sh（引数の PID）とその子を止める。
# finish_h1c.sh はその後 {−6,−5,−4,−3} 順1 を split14h/ に回し直すが、それは split14hb/ で済むので無駄になる
cd "$(dirname "$0")"; F=$1
until SPLIT=split14h:split14hb python3 summary.py all14h 14 | grep -q 'Q={-5,-4,-3} 順2 は'; do kill -0 "$F" 2>/dev/null || exit 0; sleep 60; done
desc(){ for c in $(pgrep -P "$1"); do desc "$c"; echo "$c"; done; }
ps=$(desc "$F"); echo "止める: $F $ps"; kill $ps "$F" 2>/dev/null
SPLIT=split14h:split14hb python3 summary.py all14h 14
