"""tilt.py の解を整数に丸め、T ≤ c·E の証明書として整数だけで検査する（対称性は使わず、全部の小三角形を調べる）。
切り方: 点 y から3辺へ脚（Y）／2つの角を、点 y からの2本の脚（K）か直線（H）で落とす。
使い方: verify_tilt.py FILE.npz"""
import sys,ast,itertools,numpy as np
from math import gcd,lcm,isqrt
from fractions import Fraction as Fr
z=np.load(sys.argv[1]);M=int(z['M']);x=z['x'];keys=[ast.literal_eval(s) for s in z['keys']];val=dict(zip(keys,x));S=10**9
legs=[tuple(map(int,t)) for t in z['legs']];lines=[tuple(map(int,t)) for t in z['lines']]
assert all(min(t)>0 for t in legs+lines)                       # 脚は必ず目的の辺へ、直線は角 a を切り離す
up=[((i+1,j,M-1-i-j),(i,j+1,M-1-i-j),(i,j,M-i-j)) for i in range(M) for j in range(M-i)]
dn=[((i,j+1,M-1-i-j),(i+1,j,M-1-i-j),(i+1,j+1,M-2-i-j)) for i in range(M) for j in range(M-1-i)]
cells=[tuple(sorted(c)) for c in up+dn];N=len(cells);assert N==M*M==len(set(cells));idx={c:n for n,c in enumerate(cells)}
perms=list(itertools.permutations(range(3)))
# tilt.py の小三角形の番号は、その作り方の順
from tilt import cells_of
tc=cells_of(M);tn={c:n for n,c in enumerate(tc)}
def get(kind,y,a,i,v):
    o=[]
    for p in perms:
        im=lambda a:-1 if a<0 else p.index(a)
        o.append((kind,tn[tuple(sorted(tuple(w[p[b]] for b in range(3)) for w in cells[y]))],im(a),im(i),tuple(v[p[b]] for b in range(3))))
    return int(round(val[min(o)]*S))
def vec(i,s): v=[0]*3;v[i]=-s[0]-s[1];v[(i+1)%3],v[(i+2)%3]=s;return tuple(v)
def even(T):
    """辺ごとの合計を、いちばん多い辺にそろえる（足りない分を先頭の向きに足す）。T[i] は 向き×小三角形"""
    f=np.max([t.sum(0) for t in T],0)
    for t in T: t[0]+=f-t.sum(0)
    return f
Lm={i:np.array([[get('L',y,-1,i,vec(i,s)) for y in range(N)] for s in legs],dtype=np.int64) for i in range(3)}
f=even(list(Lm.values()));mass2=2*int(f.sum());ks=set();hs=set()
leg={i:Lm[i].copy() for i in range(3)}                           # 辺 i へ向かう脚の質量（向き×小三角形）
for a in range(3):
    T={i:np.array([[get('KL',y,a,i,vec(i,s)) for y in range(N)] for s in legs],dtype=np.int64) for i in range(3) if i!=a}
    ks.add(int(even(list(T.values())).sum()))
    for i in T: assert T[i].min()>=0; leg[i]+=T[i]
H={}
for a in range(3):
    tot=0
    for p in lines:
        cf=[0]*3;cf[(a+1)%3],cf[(a+2)%3]=p;top=min(p)*M
        w=np.array([int(round(val[min(('H',j,tuple(cf[q[b]] for b in range(3))) for q in perms)]*S)) for j in range(top+1)],dtype=np.int64)
        assert w.min()>=0;H[a,p]=w;tot+=2*int(w.sum())-int(w[0]+w[-1])   # 質量の2倍（両端の節は半分）
    hs.add(tot)
assert len(ks)==len(hs)==1 and min(t.min() for t in leg.values())>=0
tot2=2*mass2+3*(2*ks.pop()+hs.pop())                            # 全質量の4倍（Y + 3/2(K+H)）
# 折れ目の線の形式と、線の交点
def prim(p,q):
    g=gcd(p,q);p,q=p//g,q//g;return (p,q) if p>0 or (p==0 and q>0) else (-p,-q)
def oflin(cf): return prim(cf[1]-cf[0],cf[2]-cf[0])             # Σcf β = 一定 を β_0 を消して (β_1,β_2) で
F=sorted({prim(vec(i,s)[2],-vec(i,s)[1]) for i in range(3) for s in legs}|{oflin([0 if b==a else p[(b-a-1)%3] for b in range(3)]) for a in range(3) for p in lines}|{(1,0),(0,1),(1,1)})
fi={g:n for n,g in enumerate(F)}
pts=set()
for c in cells:
    V=[(v[1],v[2]) for v in c];x0=min(v[0] for v in V);y0=min(v[1] for v in V);kind=sum(v[0]+v[1]-x0-y0 for v in V)==4
    pts.add((kind,x0,y0))
def arr(kind):
    V=[(1,0),(0,1),(1,1)] if kind else [(0,0),(1,0),(0,1)];out=set((Fr(a),Fr(b)) for a,b in V)
    L=[(g,k) for g in F for k in range(min(g[0]*a+g[1]*b for a,b in V),max(g[0]*a+g[1]*b for a,b in V)+1)]
    for (g,k),(h,m) in itertools.combinations(L,2):
        d=g[0]*h[1]-g[1]*h[0]
        if d:
            a,b=Fr(k*h[1]-g[1]*m,d),Fr(g[0]*m-k*h[0],d)
            if (a<=1 and b<=1 and a+b>=1) if kind else (a>=0 and b>=0 and a+b<=1): out.add((a,b))
    return out
AR=[arr(False),arr(True)]
D=lcm(*[t.denominator for A in AR for q in A for t in q])*lcm(*[abs(c) for s in legs for c in vec(0,s)])
PT=sorted({(x0+a,y0+b) for k,x0,y0 in pts for a,b in AR[k]})
B=np.array([[M*D-int(a*D)-int(b*D),int(a*D),int(b*D)] for a,b in PT],dtype=np.int64);P=len(B);assert B.min()>=0
lo=np.array(cells).min(1)*D;hi=np.array(cells).max(1)*D
R=np.zeros((P,len(F)),dtype=np.int64)                           # 形式ごとの係数 ×(S·D)
for i in range(3):
    for n,s in enumerate(legs):
        v=vec(i,s);t0=np.zeros((P,N),np.int64);t1=np.full((P,N),4*M*D,np.int64)
        for j in range(3):                                      # 点 − t v が小三角形に入る t の範囲（÷D）
            A_,B_=B[:,j][:,None]-lo[None,:,j],B[:,j][:,None]-hi[None,:,j]
            if v[j]<0: A_,B_=-B_,-A_
            c=abs(v[j])
            t0=np.maximum(t0,-((-B_)//c));t1=np.minimum(t1,A_//c)
            assert not (A_%c).any() and not (B_%c).any()        # 割り切れる（D の取り方）
        g=gcd(v[1],v[2]);R[:,fi[prim(v[2],-v[1])]]+=2*g*(np.maximum(t1-t0,0)@leg[i][n])
for (a,p),w in H.items():
    u=p[0]*B[:,(a+1)%3]+p[1]*B[:,(a+2)%3];cf=[0 if b==a else p[(b-a-1)%3] for b in range(3)]
    g=gcd(cf[1]-cf[0],cf[2]-cf[0]);j=u//D;r=u-j*D;w2=np.r_[w,np.zeros(M*max(p)+3,np.int64)]
    R[:,fi[oflin(cf)]]+=g*(w2[j]*(D-r)+w2[j+1]*r)
# 向き e の扇ごとの符号。扇は必ずどれかの形式の核に接する
pat=set()
for n,(p,q) in enumerate(F):
    e=(-q,p);s=[np.sign(a*e[0]+b*e[1]) for a,b in F]
    for t in (1,-1): s[n]=t;pat.add(tuple(int(t) for t in s))
assert all(0 not in s for s in pat) and float(np.abs(R).astype(float).sum(1).max())*max(map(lambda g:max(map(abs,g)),F))<9e18
best=0;Fa=np.array(F,dtype=np.int64)
for s in pat:
    W=(R*np.array(s))@Fa;p,q=W[:,0].astype(object),W[:,1].astype(object);best=max(best,(p*p-p*q+q*q).max())
c2=Fr(4*M*M*int(best)*16,3*(D*tot2)**2)                          # 密度 = R/(S D)、全質量 = tot2/(4S)
n=10**6;r=isqrt(c2.numerator*n*n//c2.denominator)+1
assert Fr(r,n)**2>=c2
print('整数の比較: c² =',c2.numerator,'/',c2.denominator,'≤ (',r,'/',n,')² :',c2.numerator*n*n<=r*r*c2.denominator)
print(f'M={M} 脚{legs} 直線{lines} 調べた点 {P} 個、向き {len(F)}。T ≤ c·E が c = {r}/1000000 で成り立つ（c² ≈ {float(c2):.9f}、整数の計算）')
