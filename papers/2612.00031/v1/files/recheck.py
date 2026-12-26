"""Certificate for the finite inequalities of Section 6 (orders n = 3,...,6).
For every class (k, T) and every subset phi of frames, find u in (0, 1+s)^n with E_L(u) + (n/2) log 2 < 0,
by Lemma 4.2 (type N) or, where that fails, by Lemma 5.1 (type S).
P_L(u) = |f_L(iu)|^2 is computed from the multilinear f_L with exact integers (u in 1/1000 Z), a_j(u) exactly as a rational,
logs with mpmath.iv.  The search for u is floating point (irrelevant for rigour).
usage: python recheck.py classes.txt s eps [--part i m] [--sample N seed] [--stop x] [--out file.tsv]
  --part i m   only the classes with index = i mod m (to run in parallel)
  --stop x     do not search for a better u once the margin is below -x (default 0.001)
tsv columns: margin (upper end of the interval), H^2, k, class index, phi (bit mask), type, 1000*u"""
import sys, itertools, math, random, json
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mpf
from scipy.optimize import minimize
iv.dps = 30
def det(M):
    M=[list(r) for r in M]; n=len(M); s=1; p=1
    for c in range(n):
        r=next((r for r in range(c,n) if M[r][c]),None)
        if r is None: return 0
        if r!=c: M[r],M[c]=M[c],M[r]; s=-s
        for i in range(c+1,n):
            for j in range(c+1,n): M[i][j]=(M[i][j]*M[c][c]-M[i][c]*M[c][j])//p
        p=M[c][c]
    return s*p
def fpoly(n,k,T):
    "f(z)=k det(T/k+diag z): coefficient of z^S is det T[S^c]/k^(|S^c|-1)"
    c=[0]*(1<<n)
    for S in range(1<<n):
        I=[i for i in range(n) if not S>>i&1]
        d=det([[T[i][j] for j in I] for i in I]) if I else 1
        q=Fr(d*k,k**len(I)); assert q.denominator==1; c[S]=int(q)
    return c
def flip(c,n,phi):
    "z_j -> -1/z_j, times z_j, for j in phi"
    return [ (-1 if bin(~S&phi&((1<<n)-1)).count('1')%2 else 1)*c[S^phi] for S in range(1<<n)]
PW=[(1,0),(0,1),(-1,0),(0,-1)]
def evalAB(c,n,U,den):
    "den^n f(iu), u=U/den: integers (Re,Im)"
    re=[x for x in c]; 
    vec=[(x,0) for x in c]
    for j in range(n-1,-1,-1):
        h=1<<j; vec=[(vec[S][0]*den-U[j]*vec[S+h][1], vec[S][1]*den+U[j]*vec[S+h][0]) for S in range(h)]
    return vec[0]
def P_and_a(c,n,U,den):
    A,B=evalAB(c,n,U,den); N=A*A+B*B; a=[]
    for j in range(n):  # u_j d_j f(iu): keep only terms with z_j
        cj=[x if S>>j&1 else 0 for S,x in enumerate(c)]
        X,Y=evalAB(cj,n,U,den); a.append(Fr(A*X+B*Y,N))
    return Fr(N,den**(2*n)),a
L=lambda q: iv.log(iv.mpf(q.numerator)/iv.mpf(q.denominator))
class Chk:
    def __init__(s,n,sv,eps):
        s.n=n; s.s=Fr(sv); s.al=Fr(1,2)-Fr(eps); s.be=Fr(1,2)+Fr(eps); s.ys=1+s.s
        s.fs,s.fa,s.fb,s.fy=map(float,(s.s,s.al,s.be,s.ys))
    def w(s,u):   # interval
        if u==1: return iv.mpf(0)
        co=(s.be if u>1 else s.al)*s.s
        return iv.mpf(co.numerator)/co.denominator*L(s.s/(1+s.s-u))
    def fw(s,u): return np.where(u>=1,s.fb,s.fa)*s.fs*np.log(s.fs/(1+s.fs-u))
    def logm(s,a,u):
        r=s.ys-u
        if 2*a>=1 or r<=2*a*s.ys: return iv.mpf(0)
        x0=-(2*a*s.ys**2+r*r)/((1+2*a)*s.ys*r); re=s.ys+r*x0; ab=s.ys**2+r*r+2*s.ys*r*x0
        e=a-Fr(1,2); return L(re)+iv.mpf(e.numerator)/e.denominator*L(ab)-2*(iv.mpf(a.numerator)/a.denominator)*L(u)
    def EN(s,c,U,den=1000):
        P,a=P_and_a(c,s.n,U,den); u=[Fr(x,den) for x in U]
        return sum((s.w(x) for x in u),iv.mpf(0))-(L(P)+sum((s.logm(a[j],u[j]) for j in range(s.n)),iv.mpf(0)))/2
    # float versions
    def fprep(s,c):
        return np.array([x*1j**bin(S).count('1') for S,x in enumerate(c)])
    def fEN(s,cc,u):
        n=s.n
        if np.any(u<=0.05)|np.any(u>=s.fy-0.05): return 1e3
        # suffix contraction gives f; derivatives by a loop
        m=np.ones(1)
        for j in range(n): m=np.concatenate([m,m*u[j]])
        t=cc*m; f=t.sum(); P=abs(f)**2; a=np.array([(f.conjugate()*t[MASK[n][j]].sum()).real/P for j in range(n)])
        r=s.fy-u; lm=0.
        for j in range(n):
            if 2*a[j]<1 and r[j]>2*a[j]*s.fy:
                x0=-(2*a[j]*s.fy**2+r[j]**2)/((1+2*a[j])*s.fy*r[j]); lm+=math.log(s.fy+r[j]*x0)+(a[j]-.5)*math.log(s.fy**2+r[j]**2+2*s.fy*r[j]*x0)-2*a[j]*math.log(u[j])
        return float(s.fw(u).sum())-(math.log(P)+lm)/2
    # Lemma S
    def decomp(s,c):
        "find l_j=c_j z+d_j, nu_j>=0 with d_j d_jf - c_j f|0 = nu_j prod_{k!=j} l_k (exactly). returns (l,nu) or None"
        n=s.n; cand=[]
        dirs=[(0,1)]+[(p,q) for p in range(1,4) for q in range(-5,6) if math.gcd(p,abs(q))==1]
        idx=[[S for S in range(1<<n) if not S>>j&1] for j in range(n)]
        for j in range(n):
            cj=[]
            for (p,q) in dirs:
                W={S:q*c[S|1<<j]-p*c[S] for S in idx[j]}; r=rank1(W,n,j)
                if r: cj.append(((p,q),W,r))
            if not cj: return None
            cand.append(cj)
        for ch in itertools.product(*cand):
            l=[x[0] for x in ch]; nu=[]
            for j in range(n):
                g=None
                for S in idx[j]:
                    pr=1
                    for k in range(n):
                        if k!=j: pr*= l[k][0] if S>>k&1 else l[k][1]
                    W=ch[j][1][S]
                    if pr==0:
                        if W: g='x';break
                    else:
                        v=Fr(W,pr)
                        if g is None: g=v
                        elif g!=v: g='x';break
                if g in ('x',None): break
                nu.append(g)
            if len(nu)==n and (all(v>=0 for v in nu) or all(v<=0 for v in nu)): return l,[abs(v) for v in nu]
        return None
    def logF(s,dec,U,den=1000):
        "interval lower bound of log min F over the polycircle, frames l in {1,z}"
        l,nu=dec; n=s.n; u=[Fr(x,den) for x in U]
        nu=[nu[j] for j in range(n)]
        Phi=[j for j in range(n) if l[j]==(1,0)]
        if any(l[j] not in((1,0),(0,1)) for j in range(n)): return None
        C=sum((nu[j]*u[j] for j in range(n) if j not in Phi),Fr(0))+sum((nu[j]/(2*s.ys) for j in Phi),Fr(0))
        b={j:nu[j]*(s.ys**2-(s.ys-u[j])**2)/(2*s.ys) for j in Phi}
        lo={j:u[j] for j in Phi}; hi={j:2*s.ys-u[j] for j in Phi}
        if not Phi: return L(C)
        # approximate minimiser: coordinate descent in rho
        rho={j:float(lo[j]) for j in Phi}; fC=float(C); fb={j:float(b[j]) for j in Phi}
        for _ in range(200):
            for j in Phi:
                K=fC+sum(fb[i]/rho[i]**2 for i in Phi if i!=j); rho[j]=min(max(math.sqrt(fb[j]/K),float(lo[j])),float(hi[j]))
        R={j:min(max(Fr(round(rho[j]*10**6),10**6),lo[j]),hi[j]) for j in Phi}
        tot=C+sum(b[j]/R[j]**2 for j in Phi); v=L(tot)+sum((L(R[j]) for j in Phi),iv.mpf(0))
        for j in Phi:
            g=1-2*b[j]/R[j]**2/tot; e=lo[j] if g>0 else hi[j]
            if g: v+=iv.mpf(g.numerator)/g.denominator*(L(e)-L(R[j]))
        return v
    def ES(s,dec,U,den=1000):
        v=s.logF(dec,U,den)
        return None if v is None else sum((s.w(Fr(x,den)) for x in U),iv.mpf(0))-v
def rank1(W,n,j):
    S0=next((S for S in W if W[S]),None)
    if S0 is None: return True  # nu_j=0
    o=[k for k in range(n) if k!=j]
    for S in W:
        for k in o:
            # W[S]*W[S0 with bit..]: product form <=> W[S]W[S'] = W[S^swap]W[S'^swap] in each coordinate
            t=1<<k
            if (S^S0)&t and W[S]*W[S0]!=W[S^t]*W[S0^t]: return False
    return True
MASK={n:[np.array([S for S in range(1<<n) if S>>j&1]) for j in range(n)] for n in range(2,8)}
def key(c):  # P only depends on f up to sign and z->-z
    n=int(math.log2(len(c))); d=[x*(-1)**bin(S).count('1') for S,x in enumerate(c)]
    return max(tuple(c),tuple(-x for x in c),tuple(d),tuple(-x for x in d))
STOP=1e-3
def search(ck,c,obj,a1,thr):
    n=ck.n; best=(obj(np.ones(n)),np.ones(n))
    if best[0]<thr-STOP: return best
    st=[np.array([hi if a>.5+1e-9 else lo if a<.5-1e-9 else 1. for a in a1]) for lo,hi in((.75,1.33),(.6,1.6),(.9,1.1),(.75,1.0),(1.0,1.33))]+[np.full(n,.75),np.full(n,1.33)]
    for x in st:
        for _ in range(3):
            r=minimize(obj,x,method='Nelder-Mead',options=dict(maxiter=900*1,xatol=2e-4,fatol=1e-7)); x=r.x
            if r.fun<best[0]-1e-6: best=(r.fun,r.x)
            else: break
        if best[0]<thr-0.02: break
    return best
def main():
    global STOP
    av=sys.argv; STOP=float(av[av.index('--stop')+1]) if '--stop' in av else STOP; fn=av[1]; rows=[list(map(int,l.split())) for l in open(fn)]; n=math.isqrt(len(rows[0])-2)
    ck=Chk(n,Fr(av[2]),Fr(av[3])); thr=-(n/2)*math.log(2); ithr=-iv.mpf(n)/2*iv.log(iv.mpf(2))
    items=[(i,phi) for i in range(len(rows)) for phi in range(1<<n)]
    if '--sample' in av: k=av.index('--sample'); items=random.Random(int(av[k+2])).sample(items,int(av[k+1]))
    if '--part' in av: k=av.index('--part'); items=[x for x in items if x[0]%int(av[k+2])==int(av[k+1])]
    seen={}; res=[]; out=open(av[av.index('--out')+1],'w') if '--out' in av else None; nS=0; nF=0; cache={}
    for i,phi in items:
        k,H=rows[i][:2]; T=[rows[i][2+n*a:2+n*a+n] for a in range(n)]
        if i not in cache: cache={i:fpoly(n,k,T)}
        c=flip(cache[i],n,phi); ky=key(c)
        if ky in seen: continue
        seen[ky]=1; P1,a1=P_and_a(c,n,[1]*n,1); assert P1==H
        cc=ck.fprep(c); v,u=search(ck,c,lambda x:ck.fEN(cc,x),[float(a) for a in a1],thr)
        U=[round(x*1000) for x in u]; assert all(0<x<1000*ck.ys for x in U); m=(ck.EN(c,U)-ithr).b; typ='N'; nF+=not m<0
        if not m<-STOP:   # Lemma 4.2 fails (or, with --stop, leaves a small margin): try Lemma 5.1
            dec=ck.decomp(c)
            if dec:
                obj=lambda x: 1e3 if np.any(x<.05)|np.any(x>ck.fy-.05) else fES(ck,dec,x)
                if all(l in((1,0),(0,1)) for l in dec[0]):
                    v,u=search(ck,c,obj,[float(a) for a in a1],thr); U2=[round(x*1000) for x in u]; e=ck.ES(dec,U2)
                    if e is not None and (e-ithr).b<m: m=(e-ithr).b; U=U2; typ='S'; nS+=1
        res.append((float(m),H,k,i,format(phi,'0%db'%n)[::-1],typ,U))
        if out: print(*[float(m),H,k,i,phi,typ,U],sep='\t',file=out)
    res.sort(reverse=True); bad=[r for r in res if not r[0]<0]
    print(f"n={n} s={av[2]} eps={av[3]} items={len(items)} distinct P={len(res)} Lemma 4.2 not enough={nF} best margin from Lemma 5.1={nS} FAIL={len(bad)}")
    for r in (bad[:20] or res[:12]): print(' ',r)
def fES(ck,dec,x):
    l,nu=dec; n=ck.n; y=ck.fy; Phi=[j for j in range(n) if l[j]==(1,0)]
    C=sum(float(nu[j])*x[j] for j in range(n) if j not in Phi)+sum(float(nu[j]) for j in Phi)/(2*y)
    b={j:float(nu[j])*(y*y-(y-x[j])**2)/(2*y) for j in Phi}; rho={j:x[j] for j in Phi}
    for _ in range(40):
        for j in Phi:
            K=C+sum(b[i]/rho[i]**2 for i in Phi if i!=j); rho[j]=min(max(math.sqrt(b[j]/K),x[j]),2*y-x[j])
    return float(ck.fw(x).sum())-sum(math.log(rho[j]) for j in Phi)-math.log(C+sum(b[j]/rho[j]**2 for j in Phi))
if __name__=='__main__': main()
