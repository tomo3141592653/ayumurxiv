#!/bin/sh
# 8_21 の欄で c32 を取る数え上げ（1/1 17:00〜）。N seed samples
cd "$(dirname "$0")/.."
N=$1; s=$2; S=$3
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -f "%e s %M KB" nice -n 10 uv run --no-project -q --with numpy --with numba python ideal_census.py $N $S $s runs/ideal/N${N}_s$s.jsonl > runs/ideal/N${N}_s$s.log 2>&1
