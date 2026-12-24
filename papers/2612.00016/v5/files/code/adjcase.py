"""隣り合う Type I を、W′（t₁(p+1) の証人の窓、最も遅い証人）の谷の深さと、深い谷の最初の下り d₁(p−1), d₂(p−2) の払われ方で分ける。python3 adjcase.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
C=collections.Counter(); EX={}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    t1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    for p in t1:
        if p+1 not in t1: continue
        d2=t1[p+1]; L=p-1
        s=next(s for s in range(d2,-1,-1) if u[s]==L and P[d2+1]-P[s]-(d2+1-s)*L==-1)
        # 谷を切り出す
        vals=[]; i=s
        while i<=d2:
            if u[i]==L and i<d2 and w[i]=='-':
                j=i+1
                while u[j]<L: j+=1
                vals.append((i,j))  # 下り i から j で L に戻る
                i=j
            else: i+=1
        depth=max((L-min(u[a+1:b]) for a,b in vals),default=0)
        deep=[v for v in vals if L-min(u[v[0]+1:v[1]])==depth][0]
        a,b=deep
        d1=cnt[a]
        d2_=next(cnt[k] for k in range(a+1,b) if w[k]=='-' and u[k]==L-1) if depth>=2 else None
        N0=len(vals); N1=sum(1 for k in range(s,d2) if w[k]=='-' and u[k]==L-1); N2=sum(1 for k in range(s,d2) if w[k]=='-' and u[k]==L-2)
        D2in=[u[k]-L for k in range(s,d2) if w[k]=='-' and cnt[k]==2]
        key=(f"窓の中の2回払いの高さ(p−1基準){sorted(set(D2in))}", f"深さ{min(depth,4)}", f"d1払い{d1}", f"d2払い{d2_}", f"N0={min(N0,3)}", f"N1={min(N1,3)}", f"N2={min(N2,3)}")
        C[key]+=1; EX.setdefault(key,(sum(c(h) for h in range(p-4,p+1)),[c(h) for h in range(p-4,p+1)],len(w)))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
for k,v in sorted(C.items()): print(v,k,EX[k])
