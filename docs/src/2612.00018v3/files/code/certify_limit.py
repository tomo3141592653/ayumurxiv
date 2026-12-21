"""§7 の極限 γ_∞ = 2/e* を W_n の一つの置き方 x から両側で挟む（整数と有理数だけ）。
上から（e* の下界）: 双対。各辺 f_e = w_e·d_e/ν_e（|f_e| ≤ w_e）。g_v = f の発散（端子も含む）として
   E(W_n) ≥ Σ_端子 g_t·e_t + Σ_内側 min_t g_v·e_t、 さらに Cor. 7.4 で γ_∞ ≤ (2n+1)/(E(W_n)+3/4)。
下から（e* の上界）: x を三角形分割で補間した写像 F_x について (n−1)·ℰ(F_x) ≤ E(x) − J(x)、
   J(x) = ¼ Σ_a (L_0^a + L_{n−1}^a)（外周の折れ線と、角の頂点から端子への辺）。
使い方: certify_limit.py FILE.npz"""
import sys, numpy as np
from math import isqrt
from fractions import Fraction as Fr
D=10**12; SC=10**12
def up(q):   # 有理数 q ≥ 0 の平方根を 1/SC 単位で切り上げ
    v=q*SC*SC; a=-(-v.numerator//v.denominator); r=isqrt(a); return Fr(r if r*r>=a else r+1,SC)
def dn(q):   # 切り下げ
    v=q*SC*SC; a=v.numerator//v.denominator; return Fr(isqrt(a),SC)
def dist2(p,q): return Fr(sum((a-b)**2 for a,b in zip(p,q)),2*D*D)      # 辺1の正三角形、重心座標の差
def run(n,B):
    k=n-1; P={(i,j):tuple(int(v) for v in B[m]) for m,(i,j) in enumerate((i,j) for i in range(n) for j in range(n-i))}
    assert all(sum(p)==D and min(p)>=0 for p in P.values())
    corner=[tuple(D*(c==t) for t in range(3)) for c in range(3)]
    Eup=Fr(0); g={v:[Fr(0)]*3 for v in P}; gt=[[Fr(0)]*3 for _ in range(3)]; lowsum=Fr(0)
    def edge(pu,pv,w,u,v=None,t=None):
        nonlocal Eup
        Eup+=w*up(dist2(pu,pv))
        d=[a-b for a,b in zip(pu,pv)]; dd=sum(x*x for x in d)
        if dd==0: return
        nu=isqrt(dd//2); nu=nu if 2*nu*nu>=dd else nu+1
        f=[Fr(w)*x/nu for x in d]                      # 和0 の3成分、|f| ≤ w
        g[u]=[a+b for a,b in zip(g[u],f)]
        if v is not None: g[v]=[a-b for a,b in zip(g[v],f)]
        else: gt[t]=[a-b for a,b in zip(gt[t],f)]
    for (i,j),p in P.items():
        for a,b in ((1,-1),(1,0),(0,1)):
            q=(i+a,j+b)
            if q in P: edge(p,P[q],Fr(1,2),(i,j),q)
        for c,z in enumerate((i,j,k-i-j)):
            if z==0: edge(p,corner[c],1,(i,j),t=c)
    # Σ g·y（y は重心座標/D の点）。内積は ½Σ f_a δ_a だが g の和は0 なので g·y = ½Σ g_a y_a/D で点の取り方によらない
    dot=lambda gv,pt: sum(a*b for a,b in zip(gv,pt))/2/D
    LB=Fr(0); U=10**15
    for t in range(3): v=dot(gt[t],corner[t]); LB+=Fr((v*U).numerator//(v*U).denominator,U)
    for v,gv in g.items():
        m=min(dot(gv,corner[t]) for t in range(3)); LB+=Fr((m*U).numerator//(m*U).denominator,U)
    # J の下界: J = ¼ Σ_a (L_0^a + L_{n−1}^a)。L_0^a は外周の一辺に並ぶ頂点の折れ線と両端の端子辺、L_{n−1}^a は角の頂点から2つの端子へ
    def strings(c):     # 座標 c を固定した文字列の頂点の並び（c 以外の2座標の小さい方の端子から）
        o=[t for t in range(3) if t!=c]
        def at(fix,s):
            v=[0,0,0]; v[c]=fix; v[o[0]]=s; v[o[1]]=k-fix-s; return P[(v[0],v[1])]
        L0=[corner[o[0]]]+[at(0,s) for s in range(k+1)]+[corner[o[1]]]   # s=0 の端は座標 o[0] が0 → 端子 o[0]
        Lm=[corner[o[0]],at(k,0),corner[o[1]]]
        return L0,Lm
    J=Fr(0)
    for c in range(3):
        for pts in strings(c):
            J+=sum(dn(dist2(pts[t],pts[t+1])) for t in range(len(pts)-1))
    J/=4
    return Eup,LB,J
if __name__=='__main__':
    z=np.load(sys.argv[1]); n=int(z['n']); Eup,LB,J=run(n,z['B'])
    f9=lambda r:float(r)
    lo=Fr(2*(n-1))/(Eup-J); hi=Fr(2*n+1)/(LB+Fr(3,4))
    print(f'n={n}: {f9(LB/n):.10f} ≤ E(W_n)/n ≤ {f9(Eup/n):.10f}, J ≥ {f9(J):.9f}')
    eu=(Eup-J)/(n-1); eu12=-(-eu.numerator*10**12//eu.denominator)
    print(f'  e* ≤ (E(x)−J)/(n−1) ≤ {eu12}/10^12（切り上げ）, 2·10^12/{eu12} = {2*10**12/eu12:.12f}')
    assert 2*10**12*10**9 >= 1168452588*eu12   # 2/e* ≥ 1.168452588
    print(f'  {(lo.numerator*10**9//lo.denominator)/1e9:.9f} ≤ γ_∞ = 2/e* ≤ {(-(-hi.numerator*10**9//hi.denominator))/1e9:.9f}（下は切り下げ、上は切り上げ）')
