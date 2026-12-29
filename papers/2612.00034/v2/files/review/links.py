"""独立な検算1: リンク変数を直接足す（双対も流束の保存則も使わない）。
2x1 の箱・1層。木ゲージをとらず、Z6 のリンクを1本ずつ消去するテンソル縮約を z の整数点で行う（Python の整数）。
Z(A)=sum_links prod w(f_p) (-1)^{f_p 1_A}。files/ の多項式を同じ z で評価した値との比が A によらない定数になるかを見る。"""
import sys, itertools
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'../files')
import horizontal, vertical
e=(0,1,3,4,3,1)
def direct(Lx,Ly,D,A,z):
    H=2*D; n=(Lx,Ly,H)
    links={}
    for x in itertools.product(range(Lx+1),range(Ly+1),range(H+1)):
        for m in range(3):
            if x[m]<n[m]: links[(x,m)]=len(links)
    # 最大木をゲージ固定で 0 に
    par={}
    def f(v):
        while par.setdefault(v,v)!=v: v=par[v]
        return v
    fixed=set()
    for (x,m) in links:
        y=list(x); y[m]+=1; a,b=f(x),f(tuple(y))
        if a!=b: par[a]=b; fixed.add((x,m))
    fac=[]
    for x in itertools.product(range(Lx+1),range(Ly+1),range(H+1)):
        for m,k in ((0,1),(0,2),(1,2)):
            if x[m]<n[m] and x[k]<n[k]:
                xm=list(x); xm[m]+=1; xk=list(x); xk[k]+=1
                ls=[((x),m,1),(tuple(xm),k,1),(tuple(xk),m,-1),(x,k,-1)]
                ls=[(links[(p,q)],s) for p,q,s in ls if (p,q) not in fixed]
                inA=(m,k)==(0,1) and x[2]==D and (A>>(x[0]*Ly+x[1])&1)
                t=np.empty((6,)*len(ls),dtype=object)
                for c in itertools.product(range(6),repeat=len(ls)):
                    v=sum(s*u for (_,s),u in zip(ls,c))%6
                    t[c]=z**e[v]*(-1 if inA and v%2 else 1)
                fac.append(([l for l,_ in ls],t))
    allv=set(v for vs,_ in fac for v in vs); mx=0
    const=1
    while allv:
        v=min(allv,key=lambda v:len(set().union(*[set(q) for q,_ in fac if v in q])))
        us=[(q,t) for q,t in fac if v in q]; fac=[(q,t) for q,t in fac if v not in q]
        out=sorted(set().union(*[set(q) for q,_ in us])-{v}); al=[v]+out; mx=max(mx,len(al))
        r=None
        for q,t in us:
            o=sorted(range(len(q)),key=lambda i:al.index(q[i])); t=t.transpose(o); q=[q[i] for i in o]
            t=t.reshape([6 if a in q else 1 for a in al]); r=t if r is None else r*t
        r=r.sum(axis=0) if out else r.sum()
        allv.discard(v)
        if out: fac.append((out,r))
        else: const*=r
    for q,t in fac: const*=t[()] if hasattr(t,'shape') else t
    return const,mx
for box in ((1,1,1),(2,1,1),):
    n=box[0]*box[1]
    P,_=vertical.allZ(*box) if n>1 else horizontal.allZ(*box)
    for z in (2,3,-2):
        rs=set()
        for A in range(2**n):
            d,mx=direct(*box,A,z); rs.add(Fr(int(P[A](z)),int(d)))
        print(box,'z=',z,'比 files/直接 =',rs,'width',mx,flush=True)
