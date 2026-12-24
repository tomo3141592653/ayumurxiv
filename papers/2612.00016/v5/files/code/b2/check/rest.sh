#!/bin/bash
# reruns of the sets that hit a time or array limit: rest.sh g K timeout < list of Q
while read g K Q; do timeout $1 ./indep search $g $K "$Q" both 1e18 0 2>&1; r=$?; [ $r = 124 ] && echo "g=$g K=$K Q={$Q} TIMEOUT $1"; [ $r = 1 ] && echo "g=$g K=$K Q={$Q} ARRAY LIMIT"; done
