#!/bin/bash
# all14h を後ろから埋める2本目。表 0.8GB（1GB 未満なので 2GB の本線と並べてよい）。同じフォルダに書くが、run_all.sh は先にファイルを作った方だけが回すので重ならない
cd "$(dirname "$0")"
TL=7200 BIN=./hs_h1 ./run_all.sh 0,1,2 - 14 all14h 1 0.8 rev
