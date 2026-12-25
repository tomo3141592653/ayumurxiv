#!/bin/bash
# 追い出し式の表の版 hs_h1 で、四連 f ≥ 12（32 本、出力 f12h/）と (C) ≥ 14（128 本、出力 all14h/）を回し直す。2GB で1本ずつ
cd "$(dirname "$0")"
TL=7200 BIN=./hs_h1 ./run_all.sh -2,-1,0,1 - 12 f12h 1 2
TL=7200 BIN=./hs_h1 ./run_all.sh 0,1,2 - 14 all14h 1 2
