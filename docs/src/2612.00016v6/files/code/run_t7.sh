#!/bin/bash
# T(7) を求める（論文では T(7) ≤ 67 が上界だけ）。結果 t7.txt、進み具合 t7.err
cd "$(dirname "$0")"
./tsolve 7 67 > t7.txt 2> t7.err
echo 終了
