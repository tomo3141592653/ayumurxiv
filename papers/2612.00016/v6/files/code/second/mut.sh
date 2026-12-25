#!/bin/bash
# わざと強くした版（mut=1..14）が本物の語を切るか。b10 と q11 と (0,1) の前提で
prlimit --core=1:1 --pid $$; P=$1; m=$2
for a in "-5 0,1 -" "-6 -2,0,1 -1" "-7 -3,0,1 -1,-2"; do RELMAX=0 timeout 25 ./ws guide $a $P bits=10 secs=0 mut=$m | tail -1 | sed "s/ (Q.*//; s/^/変更$m [$a] /"; done
