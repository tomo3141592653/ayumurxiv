#!/bin/bash
# 証明器をわざと1か所きつくした版が、本物の語を切るか（なぞる検査に目があるか）。mut.sh LO REQ FORB 語…
cd "$(dirname "$0")"; LO=$1 R=$2 F=$3; shift 3; T=$(mktemp -d); cat "$@" > $T/g
m(){ mkdir $T/$1; cp *.h hs.cpp $T/$1/; sed -i "$3" $T/$1/$2; if cmp -s $2 $T/$1/$2; then echo "$1: 書き替わらなかった"; return; fi; g++ -O2 -march=native -DLOH=$LO -o $T/$1/hs $T/$1/hs.cpp && echo "LO=$LO $1: $(BCAP=4 timeout 50 $T/$1/hs guide $R $F 0.3 17 < $T/g | tail -1)"; }
export LO R F
( m 元 hs.cpp 's/^#include <cstdio>/#include <cstdio> /'; m W_n-2 hs.cpp 's/max(un-3,S.djn-1)/max(un-2,S.djn-1)/'; m W_g hs.cpp 's/max(un-3,S.djn-1)/max(un-3,S.djn)/' ) &
( m 深い束の和 hs.cpp 's/a.v\[j\]=2\*(LO-1)-1/a.v[j]=2*(LO-1)-2/'; m AR hs.cpp 's/S.wa\[i\]-4)/S.wa[i]-3)/'; m 深い束1時刻 hs.cpp 's/E a=K0(LO-1),n=K0(1)/E a=K0(LO),n=K0(1)/'; m TestW hs.cpp 's/max(e,nin+sing-o-3)/max(e,nin+sing-o-2)/' ) & wait; rm -r $T
