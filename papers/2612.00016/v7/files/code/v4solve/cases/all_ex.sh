#!/bin/bash
# (b) K=9 と (a) K=10 を 1 本ずつ並べて回す
cd "$(dirname "$0")"; EX=-3 ./run_ex.sh 9 b9_ex.out 1 & EX=-2 ./run_ex.sh 10 a10_ex.out 1 & wait; echo "終わり"
