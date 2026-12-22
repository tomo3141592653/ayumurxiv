#!/bin/bash
cd "$(dirname "$0")"
for n in 23 24 25 26 27 28 29 30; do ./d2check $n | tail -3; done > d2check.txt 2>&1
echo 終了 >> d2check.txt
