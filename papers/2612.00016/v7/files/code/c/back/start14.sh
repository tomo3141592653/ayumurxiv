#!/bin/bash
cd "$(dirname "$0")"; TL=7200 BIN=./hs_e3 ./run_all.sh 0,1,2 - 14 all14 1 2; echo "終わり $(date)"
