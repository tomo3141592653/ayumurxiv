"""規則 V3 を長さ N までの全部の語で確かめ、送り手が 2 人以上の高さの重なり方と最小の余裕を数える。python3 det3_exh.py N"""
import sys, itertools, collections
N=int(sys.argv[1]); sys.argv=['x']
from detrule3 import senders
bad=0; ov=collections.Counter(); mins={}
for n in range(1,N+1):
    for tup in itertools.product("+-",repeat=n):
        w="".join(tup); S,tab,c,typ,u=senders(w)
        for h,L in S.items():
            T=sum(k for *_,k in L)
            if T>c(h): bad+=1
            if len(L)>=2:
                sig=tuple(sorted((r,p-h) for p,r,k in L)); ov[sig]+=1; mins[sig]=min(mins.get(sig,99),c(h)-T)
    print(n,"破れ",bad,"重なり",sum(ov.values()),flush=True)
for s in ov: print(s,ov[s],"最小の余裕",mins[s])
