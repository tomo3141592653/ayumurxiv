#!/bin/sh
# start at 03:30 (no big jobs 02:20-03:30); 6 single-core runs, a few MB each
now=$(date +%s); t=$(date -d "03:30" +%s); [ $t -gt $now ] && sleep $((t-now))
cd "$(dirname "$0")/.."
for s in 21 22 23; do
  for k in 3_1:24 4_1:30; do n=${k%%:*}; lo=${k##*:}
    ( /usr/bin/time -f "%e s %M KB" ./bfacf_wl init/$n.xyz $lo 1024 $s runs/s1024_${n}_s$s 1e-6 20 > runs/s1024_${n}_s$s.log 2>&1 ) &
  done
done
wait
