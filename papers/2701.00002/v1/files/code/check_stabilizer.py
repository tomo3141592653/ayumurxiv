"""安定化状態の恒等式を小さい状態ベクトルで確かめる（グラフ状態、p=2,3、場所は1頂点ずつ）。
 (1) psi⊗conj(psi) を場所ごとの Weyl 基底に直すと、係数は 安定化群 S の上だけで、絶対値が一定
 (2) A⊗A の (g,h)->(g+h,h) 後の係数 = [A⊗B の係数] × 場所ごとの位相
 (3) p≡3 mod 4 で conj(psi)^2 と psi^2 が場所ごとの線形置換で一致（a^2+b^2=-1）
"""
import numpy as np, itertools, random
def graph_state(A,p):
    n=len(A);w=np.exp(2j*np.pi/p);v=np.zeros((p,)*n,complex)
    for x in itertools.product(range(p),repeat=n):
        v[x]=w**(sum(A[i][j]*x[i]*x[j] for i in range(n) for j in range(i))%p)
    return v/p**(n/2)
def weyl(p):
    w=np.exp(2j*np.pi/p);X=np.roll(np.eye(p),1,axis=0);Z=np.diag(w**np.arange(p))
    return {(a,b):np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a in range(p) for b in range(p)}
def coeffs(v,p):
    n=v.ndim;W=weyl(p);out={}
    for g in itertools.product(W,repeat=n):
        u=v
        for i,(a,b) in enumerate(g): u=np.moveaxis(np.tensordot(W[a,b],u,axes=(1,i)),0,i)
        out[g]=np.vdot(u,v)   # <W_g psi|psi>
    return out
rng=random.Random(1)
for p,n in ((2,3),(2,4),(3,3),(3,4)):
    for t in range(2 if n==4 else 4):
        A=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i): A[i][j]=A[j][i]=rng.randrange(p)
        v=graph_state(A,p);c=coeffs(v,p);S=[g for g in c if abs(c[g])>1e-9]
        add=lambda g,h:tuple(((a+x)%p,(b+y)%p) for (a,b),(x,y) in zip(g,h))
        ok=len(S)==p**n and all(abs(abs(c[g])-1)<1e-9 for g in S) and all(add(g,h) in set(S) for g in S[:9] for h in S)
        # X^aZ^b X^xZ^y = w^{bx} X^{a+x}Z^{b+y} → sigma(g)sigma(h)=sigma(g+h)*prod 場所の位相
        w=np.exp(2j*np.pi/p);err=0
        for g in rng.sample(S,min(20,len(S))):
            for h in rng.sample(S,min(20,len(S))):
                ph=1
                for (a,b),(x,y) in zip(g,h): ph*=w**((b*x)%p)
                r=c[g]*c[h]/c[add(g,h)]
                err=max(err,min(abs(r-ph),abs(r-np.conj(ph))) if p==2 else min(abs(r-ph),abs(r-1/ph)))
        print(f"p={p} n={n}: |S|={len(S)} 群で絶対値一定 {ok}, コサイクルが場所ごとの積か 誤差 {err:.1e}")
p=3;n=3;A=[[0,1,1],[1,0,1],[1,1,0]];v=graph_state(A,p)
a,b=next((a,b) for a in range(p) for b in range(p) if (a*a+b*b+1)%p==0)
e=0
for x in itertools.product(range(p),repeat=n):
    for y in itertools.product(range(p),repeat=n):
        X=tuple((a*s+b*t)%p for s,t in zip(x,y));Y=tuple((b*s-a*t)%p for s,t in zip(x,y))
        e=max(e,abs(v[X]*v[Y]-np.conj(v[x]*v[y])))
print("p=3 三角のグラフ状態: conj(psi)^2 と psi^2 の場所ごとの置換の誤差",f"{e:.1e}")
