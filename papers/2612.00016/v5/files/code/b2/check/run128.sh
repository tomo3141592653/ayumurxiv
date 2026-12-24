#!/bin/bash
# all Q for g=2, K=$1, x-6 in T_2 ("in") and not in T_2 ("out") separately, small sets first. run128.sh K out timeout ; L1=1 for x-1 in T_1 (Q without -1)
# resumable: sets already "done" in the file are skipped; any other exit is logged with its code
hs=(-5 -4 -3 -2); [ -z "$L1" ] && hs+=(-1); hs+=(1); n=${#hs[@]}
for((k=0;k<=n;k++)); do for((m=0;m<(1<<n);m++)); do c=0; q=; for((i=0;i<n;i++)); do ((m>>i&1)) && { q+=",${hs[$i]}"; c=$((c+1)); }; done
 ((c==k)) || continue
 for s in in out; do p=${q#,}; [ $s = in ] && p="-6$q"; [ -z "$p" ] && p=none
  grep -F "Q={$p} six=$s " $2 2>/dev/null | grep -q done && continue
  timeout $3 ./indep search 2 $1 "$p" $s 1e18 0 >> $2 2>> $2.err; r=$?; [ $r != 0 ] && echo "g=2 K=$1 Q={$p} six=$s EXIT $r" >> $2; done; done; done
echo ALLSETS >> $2
