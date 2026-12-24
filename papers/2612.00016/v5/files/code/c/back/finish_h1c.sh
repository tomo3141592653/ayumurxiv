#!/bin/bash
# all14h の後始末。引数の PID（本線の run_all.sh 2本）が全部終わるのを待ち、REQ 行の無い（2時間で打ち切りの）組を start_split.sh で分けて回す。
# −1 が Q に無ければ −1 でも分ける（start_split_x.sh、X=−1。重い組ばかりなので片を小さくする）。出力 split14h/。表 0.8GB で2組ずつ並べる（1GB 未満なので2本まで並べてよい）。下限の種類は run_all.sh と同じく Q の個数で選ぶ。
# 環境変数 P=並べる数（既定 2）、SKIP="Q:順 …" の組は飛ばす（別に回しているもの）。打ち切りのファイルは記録として残す（summary.py は SPLIT=split14h のとき、分けた片が場合を覆い尽くせば済みに数える）
cd "$(dirname "$0")"
for p in "$@"; do while kill -0 "$p" 2>/dev/null; do sleep 60; done; done
for f in all14h/Q*_o*.txt; do grep -q '^REQ' "$f" && continue
  b=${f#all14h/Q}; b=${b%.txt}; q=${b%_o*}; o=${b##*_o};  case " $SKIP " in *" $q:$o "*) continue;; esac; c=${q//[^,]/}; a=19; [ ${#c} -ge 2 ] && a=17; [ ${#c} -eq 0 ] && a=3
  echo "$q $o $a"; done | xargs -P"${P:-2}" -L1 bash -c 'echo "分ける Q=$0 順$1"; x=-1; case ",$0," in *,-1,*) x=;; esac; X=$x BIN=./hs_h1 OUT=split14h M=0.8 A=$2 TL=7200 ./start_split_x.sh "$0" "$1"; echo "済み Q=$0 順$1"'
SPLIT=split14h python3 summary.py all14h 14
