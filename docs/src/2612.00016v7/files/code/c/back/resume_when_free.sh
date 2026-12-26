#!/bin/bash
# pause.sh で止めた計算を、使えるメモリ（MemAvailable）が 10 分続けて 6GB 以上になったら再開して終わる。
# 12/24 朝、ほかの窓の 6.5GB の処理と重なって空きが 1GB まで落ちたので、自分で止めて待つために作った
cd "$(dirname "$0")"; n=0
while [ $n -lt 10 ]; do a=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo); if [ "$a" -ge 6 ]; then n=$((n+1)); else n=0; fi; sleep 60; done
date; ./pause.sh cont
