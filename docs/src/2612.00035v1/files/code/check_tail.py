"""tail.md の式の確かめ（証明の代わりではない）。使い方: check_tail.py n cap
 (1) |e_{n-1}(β+iT)| = n∏√(β²+τ_a²)、n=3 の境目 ΣT²/2=3β(1-β)
 (2) 隙間: β_j>=b>1 で、F に入らない連結な L は |P| >= Σβ+(b-1)min(1,b-1)。F の個数も数える
 (3) n=3, T=(t,-t,0), 1/2<β<1 で連結な L の高さの最小が 1+2β² (<3β) のまま残る"""
import itertools, sys, numpy as np
n=int(sys.argv[1]); cap=int(sys.argv[2]); rng=np.random.default_rng(5)
# (1)
for m in range(3,8):
    T=rng.normal(size=m); T-=T.mean(); b=.7; y=b+1j*T
    e=sum(np.prod(np.delete(y,j)) for j in range(m)); tau=np.roots(np.polyder(np.poly(T))).real
    assert abs(abs(e)-m*np.prod(np.sqrt(b*b+tau**2)))<1e-9
    assert abs((tau**2).sum()-(m-2)/m*(T**2).sum())<1e-9
for b in (.2,.5,.9):
    T=rng.normal(size=3); T-=T.mean(); T*=np.sqrt(6*b*(1-b)/(T**2).sum()); y=b+1j*T
    assert abs(y[0]*y[1]+y[1]*y[2]+y[2]*y[0]-3*b)<1e-12
print("(1) ok")
subs=list(itertools.combinations(range(2*n),n))
def key(M):
    p=np.rint(np.linalg.det(M[:,np.array(subs)].transpose(1,0,2))).astype(int)
    return tuple(p*np.sign(p[np.nonzero(p)[0][0]]))
I=np.eye(2*n,dtype=int); G=[]
for j in range(n):
    J=I.copy(); J[j,j]=J[n+j,n+j]=0; J[j,n+j]=1; J[n+j,j]=-1; G.append(J)
    for s in (1,-1): T=I.copy(); T[j,n+j]=s; G.append(T)
for i,j in itertools.combinations(range(n),2):
    for s in (1,-1): T=I.copy(); T[i,n+j]=T[j,n+i]=s; G.append(T)
M0=np.zeros((n,2*n),int); M0[0,:n]=1  # F の格子 Σe_j ⊕ {y_1+…+y_n=0} から始める（連結なものが多く集まる）
for j in range(1,n): M0[j,n]=1; M0[j,n+j]=-1
seen={key(M0):M0}; fr=[M0]
while fr and len(seen)<cap:
    nx=[]
    for M in fr:
        for g in G:
            N=M@g
            if np.abs(N).max()<=6 and (k:=key(N)) not in seen: seen[k]=N; nx.append(N)
        if len(seen)>=cap: break
    fr=nx
Ms=np.array(list(seen.values())); con=np.ones(len(Ms),bool)
for r in range(1,n//2+1):
    for A in itertools.combinations(range(n),r):
        con&=np.linalg.matrix_rank(Ms[:,:,list(A)+[n+a for a in A]].astype(float))>r
Ms=Ms[con]; C=Ms[:,:,:n].astype(float); D=Ms[:,:,n:].astype(float)
P=lambda z: np.linalg.det(C*z+D)
# F: P=±(Σz+N)。乱数の複素点2つで判定
def isF():
    ok=np.ones(len(Ms),bool); N=None
    for _ in range(2):
        z=rng.normal(size=n)+1j*rng.uniform(1,2,n); p=P(z); p=p*np.sign(p.imag); q=p-z.sum()
        ok&=(abs(q.imag)<1e-8)&(abs(q.real-np.rint(q.real))<1e-8)
        if N is not None: ok&=abs(q.real-N)<1e-8
        N=q.real
    return ok,np.rint(N).astype(int)
F,N=isF(); print(f"n={n} 連結 {len(Ms)}  F: N=0 {(F&(N==0)).sum()}個 N=1 {(F&(N==1)).sum()}個 (予想 {2**(n-1)})")
for b in (1.05,1.3,2.,3.):
    w=9e9
    for t in range(300):
        be=b+rng.uniform(0,1,n)*(t%3); x=rng.uniform(-.5,.5,n)*rng.choice([1,.2,0])
        w=min(w,(abs(P(x+1j*be))[~F]-be.sum()).min())
    print(f"(2) b={b} 実際の余り {w:.4f} >= 示した余り {(b-1)*min(1,b-1):.4f}", w>=(b-1)*min(1,b-1)-1e-9)
if n==3:
    for b in (.4,.6,.9):
        for t in (3.3,50.7):
            T=np.array([t,-t,0]); H=np.sqrt(abs(P(-T+1j*b))*abs(P(T+1j*b))); m=H.min()
            print(f"(3) β={b} t={t} 最小の高さ {m:.6f} 個数 {(H<m+1e-9).sum()}  1+2β²={1+2*b*b:.4f}  3β={3*b:.4f}")
