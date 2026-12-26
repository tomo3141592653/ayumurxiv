# 固定領域・弱結合: log 比 / z^(2δ+2) と 2|1-ω^q|^2 Σ_{最短の対} binom(δ,dx)^2 の比べ。平面 Lx×Ly、上下1層、凍った境界（渦の線が箱の外へ出ない）
# 双対スピンの和でなく、凍った境界の箱の磁束の鎖 F（辺の変数 J の外微分）を直接足す: 重み w(F)、位相 ω^{qF(A)}
import itertools,sys,mpmath as mp
from math import comb
mp.mp.dps=130 if sys.argv[1:]!=['plane'] else 400
# 箱の中の自由な辺: 面の上の辺（内側）と縦の辺（内側の頂点）。境界は凍結
def run(N,Lx,Ly,q,A,B,beta,r_plane=1):   # r_plane: the plaquettes in the plane have coupling r_plane*beta
    # 双対の頂点=立方体(x,y,h=±)。双対スピン表示 (5): u(s)=Σ_k w(k)ω^{ks}、凍った境界=外の面は結合∞（u=定数、辺を切る）
    w=[mp.e**(-beta*(1-mp.cos(2*mp.pi*k/N))) for k in range(N)]
    u=[mp.re(sum(w[k]*mp.e**(2j*mp.pi*k*s/N) for k in range(N))) for s in range(N)]
    wp=[x**r_plane for x in w];up=[mp.re(sum(wp[k]*mp.e**(2j*mp.pi*k*s/N) for k in range(N))) for s in range(N)]
    st=list(itertools.product(range(N),repeat=2*Ly))
    def Z(X):
        def col(x,s):
            r=mp.mpf(1)
            for y in range(Ly):
                r*=up[(s[2*y]-s[2*y+1]-(q if (x,y) in X else 0))%N]
                if y+1<Ly:r*=u[(s[2*y]-s[2*y+2])%N]*u[(s[2*y+1]-s[2*y+3])%N]
            return r
        v={s:col(0,s) for s in st}
        for x in range(1,Lx):
            for a in range(2*Ly):
                n={}
                for s in st:n[s]=sum(v[s[:a]+(k,)+s[a+1:]]*u[(k-s[a])%N] for k in range(N))
                v=n
            v={s:v[s]*col(x,s) for s in st}
        return sum(v.values())
    r=mp.log(Z(A|B)*Z(A&B)/Z(A)/Z(B));X,Y=A-B,B-A
    dist=lambda i,j:abs(i[0]-j[0])+abs(i[1]-j[1]);m=min(dist(i,j) for i in X for j in Y)
    c=2*(2-2*mp.cos(2*mp.pi*q/N))*sum(comb(m,abs(i[0]-j[0]))**2 for i in X for j in Y if dist(i,j)==m)
    return m,r/w[1]**(2*m+2*mp.mpf(r_plane)),c
reg=[(3,2,{(0,0),(1,0)},{(1,0),(1,1)}),(3,2,{(0,0)},{(1,1),(2,0)}),(4,2,{(0,0),(1,0),(2,0)},{(1,0),(2,0),(3,1)}),(4,1,{(0,0),(1,0)},{(1,0),(2,0),(3,0)}),(3,2,{(0,0),(0,1)},{(2,0),(1,1),(2,1)})]
# "OK" means a relative difference below TOL. usage: weak_coupling.py [N,q] ; weak_coupling.py plane  (weakened or strengthened plane)
TOL=mp.mpf('1e-5')
def line(N,q,Lx,Ly,A,B,zz,rp=mp.mpf(1),name="",tol=TOL):
    beta=-mp.log(mp.mpf(zz))/(1-mp.cos(2*mp.pi/N));m,r,c=run(N,Lx,Ly,q,A,B,beta,rp);e=abs(r/c-1)
    print(N,q,(Lx,Ly),name,"δ",m,"比",mp.nstr(r,10),"式",mp.nstr(c,10),"相対差",mp.nstr(e,3),"OK" if e<tol else "ずれ",flush=True)
if sys.argv[1:]==["plane"]:   # coefficient unchanged, power 2δ+2r; corrections are of relative order z^min(1,r), so z=1e-24 for r=1/3
    for N,q in((3,1),(4,2),(6,3)):
        for Lx,Ly,A,B in reg[:2]+reg[3:4]:
            for rp in(mp.mpf(1)/3,mp.mpf(2)):line(N,q,Lx,Ly,A,B,'1e-24',rp,"r=1/3" if rp<1 else "r=2")
    sys.exit()
for N,q in([tuple(map(int,sys.argv[1].split(",")))] if len(sys.argv)>1 else [(3,1),(4,1),(4,2),(5,2),(6,1),(6,2),(6,3)]):
    for Lx,Ly,A,B in reg:
        if N>4 and Ly>1 and Lx>3:continue
        line(N,q,Lx,Ly,A,B,'1e-6')
