"""closure.cpp と別に書いた確かめ。(1) 辞書の閉包 (2) S ⊂ {0,…,N} の総当たり（定義どおりの重み付き区間の詰め込み）。python3 closure2.py [N=15]"""
import sys
from collections import deque
from functools import lru_cache
# 送り手の条件は x からの差で書く: (名, いる, いない, lo, hi, 値)
F=[("S",(0,),(),-5,-1,3),("B1o",(0,1),(-1,),-5,0,8),("B2",(0,2),(1,),-5,1,8),("B3",(0,3),(1,2),-5,2,6),("B4",(0,4),(1,2,3),-5,3,6),
   ("C",(0,1,2),(),-5,1,14),("f",(-2,-1,0,1),(),-5,0,12),("a9",(-2,0,1),(-1,),-5,0,9),("b10",(-3,0,1),(-1,-2),-7,0,10),("q11",(-2,0,1),(-1,),-6,0,11)]
def inst(p,has,F=F):
    for n,R,N,lo,hi,v in F:
        x=p-max(R)
        
        if all(has(x+r) for r in R) and not any(has(x+r) for r in N): yield x+lo,v
def M(S):
    Q={}; g=lambda j:Q.get(j,0); has=S.__contains__
    for j in range(min(S)-10,max(S)):
        Q[j]=max([Q.get(j-1,0)]+([g(lo-1)+v for lo,v in inst(j+1,has)] if j+1 in S else []))
    return Q[max(S)-1]
def closure(F,bits=6,L=7+1):
    s0=((0,)*bits,(0,)*(L+1)); lab={s0:0}; st=deque([s0])   # d[i] = Q(p−2−i) − Q(p−2)
    while st:
        s=st.popleft(); m,d=s; w=lab[s]
        for a in (0,1):
            D=0
            if a:
                has=lambda h:h==0 or (h<0 and -h<=bits and m[-h-1])
                for lo,v in inst(0,has,F): D=max(D,d[-1-lo]+v)
            nw=w+D-2*a
            if nw<0: return None,len(lab)
            t=((a,)+m[:-1],(0,)+tuple(d[i]-D for i in range(L)))
            # d′[0]=0、d′[i]=Q(p−1−i)−Q(p−1) = d[i−1] − D
            if t not in lab or nw<lab[t]: lab[t]=nw; st.append(t)
    return min(lab.values()),len(lab)
print("閉包:",closure(F),"B3 に x−1 ∉ S を足す（closure.cpp と同じ形）:",closure([f if f[0]!="B3" else ("B3",(0,3),(-1,1,2),-5,2,6) for f in F])); N=int(sys.argv[1]) if len(sys.argv)>1 else 15
b=min(((M(S)-2*len(S)),sorted(S)) for S in ({0}|{i+1 for i in range(N) if k>>i&1} for k in range(1<<N)))
print("総当たり {0..%d}: 最小"%N,b)
print("表の形で1本ずつ外す・1下げる:")
for i,f in enumerate(F): print("  ",f[0],"外す",closure(F[:i]+F[i+1:]),"/",f[5]-1,"に下げる",closure(F[:i]+[f[:5]+(f[5]-1,)]+F[i+1:]))
