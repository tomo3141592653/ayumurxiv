#!/bin/bash
# 12/24 12:5x、{−6,−4,−3} 順1 の 8 片が済んで枠が1つ空いたので、打ち切りの {−6,−5,−4,−3} 順1 と {−5,−4,−3} 順2 を別のフォルダ split14hb/ に回す
# （finish_h1c.sh が split14h/ に回すのと同じファイルに書かないため。summary.py は SPLIT=split14h:split14hb で両方を読む）
cd "$(dirname "$0")"; X=-1 BIN=./hs_h1 OUT=split14hb M=0.8 A=17 TL=7200 ./start_split_x.sh -6,-5,-4,-3 1 -5,-4,-3 2
