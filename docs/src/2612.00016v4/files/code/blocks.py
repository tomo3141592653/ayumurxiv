"""鋭いブロック X=-+++、Y=--++++-+++ の並べ方すべてで、L1(k)（2回払う下り→払われない下り、高さの差 k 以内）が成り立つ最小の k と W−D を出す。"""
import itertools, sys
from prof import prof
def need_k(w):
    u,cnt,W,tab=prof(w)
    hs=sorted(tab)
    for k in range(0,60):
        ok=True
        for a in hs:
            if not tab[a][2]: continue
            need=0
            for b in hs:
                if b<a: continue
                need+=tab[b][2]
                if not tab[b][2]: continue
                cap=sum(tab[h][0] for h in hs if a-k<=h<=b+k)
                if need>cap: ok=False;break
            if not ok: break
        if ok: return k,W-w.count('-')
    return None,W-w.count('-')
best={}
for L in range(1,int(sys.argv[1])+1):
    for seq in itertools.product("XY",repeat=L):
        w="".join("-+++" if c=="X" else "--++++-+++" for c in seq)
        k,d=need_k(w)
        if k is None or k>best.get(L,(-1,))[0]: best[L]=(k if k is not None else 99,d,"".join(seq))
    print(L,best[L],flush=True)
