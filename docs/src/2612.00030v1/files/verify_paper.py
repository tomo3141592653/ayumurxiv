"""Checks made for the paper (independent of the older scripts).
(1) Proposition 3: pinning as the limit of a large on-site stiffness; log-supermodularity of the mixture in the stiffness.
(2) Quartic counterexample: D = -6 b <x^2>^2 + O(b^2).
(3) Theorem 2, U(1) Wilson with two unequal couplings: limit formula against a direct sum over six heights.
(4) Fourier transforms used for U(1) (Graf's addition theorem).
    Each cube has three remaining outer bonds, as in the box of Section 5.3.
(5) D=3 Gaussian gauge theory on a random symmetric network: D>=0 for random regions.
(6) Proposition 7: Villain action, q=2, D -> log(2/3).
(7) MMI fails for a Gaussian membrane with a positive off-diagonal entry."""
import numpy as np, itertools
from scipy.special import ive, iv
rng=np.random.default_rng(11)
# (1)
def Z(P,k,p,lam,n):
    r=0.
    for c in itertools.product((0,1),repeat=len(P)):
        M=np.diag(lam)+sum(k[i,c[i]]*P[i] for i in range(len(P)))
        r+=np.prod([p[i,c[i]] for i in range(len(P))])*np.exp(-n/2*np.linalg.slogdet(M)[1])
    return r
mn=9; gap=0
for t in range(200):
    N=4;n=int(rng.integers(1,4));P=[]
    for _ in range(5):
        b=rng.normal(size=(2,N));P.append(b.T@b)
    k=np.exp(2*rng.normal(size=(5,2)));p=rng.random((5,2))
    l=np.exp(2*rng.normal(size=N));m=np.exp(2*rng.normal(size=N)); f=lambda x:np.log(Z(P,k,p,x,n))
    mn=min(mn,f(np.maximum(l,m))+f(np.minimum(l,m))-f(l)-f(m))
    A=[0,1,2];L=1e9;e=np.full(N,.1);big=e.copy();big[3]=L
    exact=sum(np.prod([p[i,c[i]] for i in range(5)])*np.linalg.det((np.diag(e)+sum(k[i,c[i]]*P[i] for i in range(5)))[np.ix_(A,A)])**(-n/2) for c in itertools.product((0,1),repeat=5))
    gap=max(gap,abs(L**(n/2)*Z(P,k,p,big,n)/exact-1))
print('(1) min of the log-supermodular difference %.2e ; pinning limit, max rel. error %.1e'%(mn,gap))
# (2)
x=np.linspace(-4,4,801);dx=x[1]-x[0];w=np.exp(-x**4)*dx; m2=(w*x*x).sum()/w.sum()
for b in (.1,.01,.001):
    D=np.log((w@np.exp(-b*(x[:,None]-x)**4)@w)*1/((w*np.exp(-b*x**4)).sum()**2))
    print('(2) b=%g D=%.6e  -6b<x^2>^2=%.6e'%(b,D,-6*b*m2**2))
# (3)
s=np.arange(-40,41)
W=lambda b:(lambda t:ive(np.abs(t),b)/ive(0,b))
def lim(F,h,q):
    a=h(s)**2;b=h(s)*h(s+q);e=F(s)**2;g=F(s)*F(s+q);u=np.convolve(a,g);v=np.convolve(e,b)
    return np.log((u@v)**2/(u@u)/(v@v))
def full(F,h,o,d,q,S=8):
    r=np.arange(-S,S+1);i,c,j=np.meshgrid(r,r,r,indexing='ij')
    v=F(i)*h(c-i)*F(c-j)*h(j)*(o(i)*o(c)*o(j))**3
    def Zq(Q):
        y=v
        for ax,z in enumerate(Q): y=np.moveaxis(np.tensordot(d(r[:,None]-r[None]-q*z),y,(1,ax)),0,ax)
        return (v*y).sum()
    return np.log(Zq((1,1,1))*Zq((0,1,0))/Zq((1,1,0))/Zq((0,1,1)))
for bF,bh in ((.05,1.5),(.3,1.5),(.5,2.),(2.,.5)):
    print('(3) beta_F=%g beta_h=%g limit %.5e | outer 1e4, pierced 1e-5: %.5e | outer 400, pierced 1e-3: %.5e'%(bF,bh,lim(W(bF),W(bh),1),full(W(bF),W(bh),W(1e4),W(1e-5),1),full(W(bF),W(bh),W(400),W(1e-3),1)))
# (4)
e=0
for b in (.4,2.):
    for q in (1,2,3):
        for p in (.3,1.7,2.9):
            y=2*b*np.cos(p/2); e=max(e,abs((iv(np.abs(s),b)*iv(np.abs(s+q),b)*np.exp(1j*p*s)).sum()-np.exp(-1j*p*q/2)*iv(q,y)))
print('(4) max error',e)
# (5)
mn=9
for t in range(300):
    m=9;g=np.triu(rng.random((m,m))*(rng.random((m,m))<.4),1);g=g+g.T;H=np.diag(g.sum(0)+.1*rng.random(m))-g;c=np.zeros(m);c[:6]=np.exp(2*rng.normal(size=6))
    M=np.block([[H+np.diag(c),-np.diag(c)],[-np.diag(c),H+np.diag(c)]])
    def lW(A):
        q=np.zeros(m);q[A]=1;J=np.r_[c*q,-c*q];return -.5*(q@(c*q)-J@np.linalg.solve(M,J))
    A,B=rng.random(6)<.5,rng.random(6)<.5;ix=lambda z:np.flatnonzero(z); mn=min(mn,lW(ix(A|B))+lW(ix(A&B))-lW(ix(A))-lW(ix(B)))
print('(5) min D %.2e'%mn)
# (6)
def villain(lam,oc=.01,pc=50.,S=5):
    r=np.arange(-S,S+1.);G=lambda k,x:np.exp(-k*x*x/2)
    def side(g,h,p,a):   # sum over the two heights of the outer column, as a matrix in (t,t')
        P=G(p*lam,r[:,None]-r[None]-2*a)*G(g*lam,r)[:,None]*G(g*lam,r)[None]; H=G(h*lam,r[:,None]-r[None])
        return H@P@H
    c=G(pc,r[:,None]-r[None]-2)*G(oc,r)[:,None]*G(oc,r)[None]
    Z={(a,b):(c*side(2,9,4,a)*side(9,2,4,b)).sum() for a in (0,1) for b in (0,1)}
    return np.log(Z[1,1]*Z[0,0]/Z[1,0]/Z[0,1])
print('(6) lambda=1: %.4f (cut-off 7: %.4f)  lambda=2: %.4f  lambda=6, outer 1e-6, pierced 200: %.4f  log(2/3)=%.4f'%(villain(1),villain(1,S=7),villain(2),villain(6,1e-6,200),np.log(2/3)))
M=np.full((3,3),.5)+.5*np.eye(3); print('(7) det ratio',np.linalg.det(M[:2,:2])**3/np.linalg.det(M))
