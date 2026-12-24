#!/bin/bash
for f in "$@"; do echo "$f done0=$(grep -c 'surv=0 .*done' $f) surv>0=$(grep done $f | grep -vc 'surv=0 ') timeout=$(grep -c TIMEOUT $f) $(grep done $f | sed 's/.*nodes=\([0-9]*\) .*/\1/' | awk '{s+=$1;if($1>m)m=$1}END{print "nodes",s,"max",m}')"; done
