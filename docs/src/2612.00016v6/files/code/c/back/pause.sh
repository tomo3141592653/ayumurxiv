#!/bin/bash
# 工房 recaman-c の計算（このフォルダで動いている hs_h1）を一時停止・再開する。使い方: pause.sh stop | cont | show
# 部屋係（ブレーカー対策）が使ってよい。止めるのは SIGSTOP なので、cont で続きから動く（記憶の表もそのまま）。
# 注意: 1本ごとの2時間の上限（timeout）は止めている間も進むので、長く止めると、その組は打ち切りになり後で分けて回し直す（結果は変わらない）
D=$(cd "$(dirname "$0")" && pwd)
pids=$(for p in $(pgrep -x hs_h1); do [ "$(readlink /proc/$p/cwd)" = "$D" ] && echo $p; done)
case "$1" in
  stop) [ -n "$pids" ] && kill -STOP $pids; echo "一時停止: ${pids:-なし}";;
  cont) [ -n "$pids" ] && kill -CONT $pids; echo "再開: ${pids:-なし}";;
  *) for p in $pids; do echo "$p $(ps -o stat=,rss=,etime= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline)"; done;;
esac
