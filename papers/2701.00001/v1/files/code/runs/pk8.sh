#!/bin/sh
# 8交点の最短の形の数え直し: knot nmin init seed
cd "$(dirname "$0")/.."
k=$1; lo=$2; init=$3; s=$4
DUMP_AT=$((lo+8)) nice -n 10 ./bfacf_wl3b $init $lo $((lo+400)) $s runs/sh8_$k 1e-6 > runs/sh8_$k.log 2>&1
[ -f runs/sh8_$k.short.xyz ] || { echo "no short $k"; exit 1; }
RECORD_MIN=runs/pk8_$k.rec /usr/bin/time -f "%e s %M KB" nice -n 10 ./bfacf_wl3b runs/sh8_$k.short.xyz $lo $((lo+16)) $((s+100)) runs/pk8_$k 1e-6 2000 > runs/pk8_$k.log 2>&1
echo "done $k $(tail -1 runs/pk8_$k.rec)"
