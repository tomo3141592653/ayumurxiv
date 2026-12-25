#!/bin/bash
# 12/24 11:5x、本線の片方が終わって枠が1つ空いたので、打ち切りの {−6,−4,−3} 順1 を先に 8 片に分けて回す（finish_h1c.sh は SKIP でこれを飛ばす）
cd "$(dirname "$0")"; X=-1 BIN=./hs_h1 OUT=split14h M=0.8 A=17 TL=7200 ./start_split_x.sh -6,-4,-3 1
