#!/bin/sh
# one window job: knot lo hi seed
cd "$(dirname "$0")/.."
k=$1; lo=$2; hi=$3; s=$4; o=runs/${PFX:-w}_${k}_${lo}_${hi}_s$s
/usr/bin/time -f "%e s %M KB" nice -n 10 ./${BIN:-bfacf_wl2} init/$k.xyz $lo $hi $s $o 1e-6 ${5:-20} > $o.log 2>&1
