"""Theorem 3, numbers: W1[Z2](beta'/2) = W1[Z4](beta') <= W1[Z4](beta) <= W1[Z2](beta/2) in a box with free boundary
conditions, by direct summation over the dual spins (Eq. (5) of the companion paper).  usage: sandwich_num.py nx ny hu hd"""
import sys,numpy as np
from box import *
nx,ny,hu,hd=map(int,sys.argv[1:5]);B=Box(nx,ny,hu,hd);n=len(B.cubes)
def u(N,b):
    """normalised Fourier transform of the Wilson weight; b=0 gives the indicator of 0"""
    f=np.arange(N);w=np.exp(b*(np.cos(2*np.pi*f/N)-1));h=np.array([(w*np.cos(2*np.pi*s*f/N)).sum() for s in f]);return h/h[0]
def W(N,q,b,A,cutset):
    h=u(N,b);h0=u(N,0.);k=np.arange(N);w=np.ones((N,)*n);planeb=[]
    def tab(v,a,c,sh=0):
        """factor v(s_c - s_a - sh) as an array that broadcasts over the axes a and c (None = exterior, spin 0)"""
        if a is None or c is None:
            ax=c if a is None else a;t=v[(k-sh)%N] if a is None else v[(-k-sh)%N];s=[1]*n;s[ax]=N;return t.reshape(s)
        t=v[(k[None,:]-k[:,None]-sh)%N];s=[1]*n;s[a]=N;s[c]=N
        return (t if a<c else t.T).reshape(s)
    for p,(a,c) in B.side.items():
        ia=None if a is None else B.cid[a];ic=None if c is None else B.cid[c]
        if p[1:]==(0,1) and p[0][2]==0:planeb.append((p,ia,ic));continue
        w*=tab(h0 if p in cutset else h,ia,ic)
    out=[]
    for R in(A,()):
        v=w.copy()
        for p,ia,ic in planeb:v*=tab(h,ia,ic,q*((p[0][0],p[0][1]) in R))
        out.append(v.sum())
    return out[0]/out[1]
if (nx,ny)==(2,2):regs=[[(0,0)],[(0,0),(0,1)],[(0,0),(1,1)],[(0,0),(0,1),(1,0)],B.cells]
else:regs=[[(0,0)],[(1,0),(1,1)],[(0,0),(1,0),(2,0)],[(0,0),(1,0),(1,1)],[(0,0),(1,1)],[(0,0),(1,0),(2,0),(0,1),(2,1)],[(0,0),(1,0),(0,1),(1,1)],[c for c in B.cells if c!=(2,1)],B.cells]
worst=0;order=True
for A in regs:
    C=B.cut(A)
    for b in(0.5,1.,2.,4.):
        x=[W(2,1,b/2,A,C),W(4,1,b,A,C),W(4,1,b,A,set()),W(2,1,b/2,A,set())]
        worst=max(worst,abs(x[0]/x[1]-1));order&=x[1]<=x[2]*(1+1e-13) and x[2]<=x[3]*(1+1e-13)
        print("box",B.dim,"A",A,"cut",len(C),"beta",b,"| Z2(b'/2) %.13f  Z4(b') %.13f  Z4(b) %.13f  Z2(b/2) %.13f | 1-Z4/Z2 = %.3e"%(*x,1-x[2]/x[3]),flush=True)
print("largest |Z2(b'/2)/Z4(b')-1| =",worst,"; order holds in all cases:",order)
