#!/bin/bash
# all Q (subset of {-5..g-1} minus {0 for g>=2}) united with -6, small sets first:  sets.sh g K six timeout out ; skips sets already done in out
hs=(-5 -4 -3 -2 -1); for((i=1;i<$1;i++)); do hs+=($i); done
n=${#hs[@]}
for((k=0;k<=n;k++)); do for((m=0;m<(1<<n);m++)); do c=0; q=-6; for((i=0;i<n;i++)); do ((m>>i&1)) && { q+=",${hs[$i]}"; c=$((c+1)); }; done
 ((c==k)) || continue; grep -qF "Q={$q} six" $5 2>/dev/null && continue
 timeout $4 ./indep search $1 $2 "$q" $3 1e18 0 >> $5 || echo "g=$1 K=$2 Q={$q} TIMEOUT $4" >> $5; done; done
