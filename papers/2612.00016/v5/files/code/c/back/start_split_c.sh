#!/bin/bash
# 12/24 13:5x、{−5,−4,−3} 順2 を finish_h1c.sh（split14h/、前から）と逆の順で split14hb/ に回す。start_split_b.sh は {−6,−5,−4,−3} 順1 の最後の片を残して止めたので、その片（WAITPID）が終わってから始める
cd "$(dirname "$0")"; WAITPID=$1 X=-1 BIN=./hs_h1 OUT=split14hb M=0.8 A=17 TL=7200 ./start_split_xr.sh -5,-4,-3 2
