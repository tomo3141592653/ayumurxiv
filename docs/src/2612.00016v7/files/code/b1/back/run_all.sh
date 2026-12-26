#!/bin/bash
# T_2 ∩ [x−6, x−1] − x の 64 通りを全部片づける。使い方: ./run_all.sh K 出力ファイル [並列=3]。実行ファイルは環境変数 BIN（既定 ./back1）
# 1. 各 Q で X（下の送り手だけ）。生き残り 0 ならその Q は M・R とも済み。 2. X で残った Q（x−1 ∉ Q）の s_Q を測る。 3. X で残った Q の M（s_Q つき）と R。 4. 集計
# 途中で止まっても、出力に結果の行があるものは飛ばして続ける。並列は xargs に SIGUSR1/2 で変えられる
{ # 全体を先に読み込む（走っている間に書き換えても壊れない）
cd "$(dirname "$0")"; export K=$1 out=$2 BIN=${BIN:-./back1}; P=${3:-3}; touch "$out"
python3 plan.py 1 | xargs -r -P"$P" -L1 sh -c 'nice $BIN X $K $0 0 1 >> "$out"'
python3 plan.py 2 | xargs -r -P"$P" -L1 sh -c './sq1.sh $K $0 >> "$out"'
python3 plan.py 3 | xargs -r -P"$P" -L1 sh -c 'nice $BIN $0 $K $1 0 1 $2 >> "$out"'
python3 plan.py 4 | tee -a "$out"
exit; }
