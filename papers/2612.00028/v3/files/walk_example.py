"""Theorem 2: the 2x3 plane, one dual vertex above and one below each cell, free boundary.
Dual vertices in the snake order v1..v6 = (0,0),(1,0),(1,1),(0,1),(0,2),(1,2). Weak links of the dual model: outside-v1-...-v6-outside.
Prints D in the limit, log[M(2)^2/(M(1)M(3))], and D for finite Wilson couplings (all sums have positive terms only).
`python walk_example.py exact` : Z_4, rational couplings, exact rational arithmetic (second part: a cos(2F) term, dual weight s of the
charge-2 link different from t^2; limit log[m(2)^2/(m(1)m(3))] with m(p)=(1+r)^(2p)+(1-r)^(2p), r=s/t^2)."""
import sys, itertools, math, numpy as np
from fractions import Fraction as Fr
CELLS=[(0,0),(1,0),(1,1),(0,1),(0,2),(1,2)]          # snake order; region bits below are in this order
C=(1,0,1,1,0,0);A=(1,1,1,1,0,0);B=(1,0,1,1,0,1);U=(1,1,1,1,0,1)
def M(N,q,p):
    f=lambda z:abs((1+z)**q+((1+1/z)**q if 2*q==N else 0))**2
    return sum(f(np.exp(2j*np.pi*k/N))**p for k in range(N))/N
def wilson(N,b):
    """dual weights for the Wilson coupling b, normalised to 1 at 0; b=None: infinite coupling (frozen plaquette)"""
    if b is None:return np.ones(N)
    f=np.arange(N)                                    # wrapped Bessel series: no cancellation for small b
    h=np.array([sum(math.exp(-b)*(b/2)**(2*m+abs(s+r*N))/(math.factorial(m)*math.factorial(m+abs(s+r*N))) for r in range(-3,4) for m in range(40)) for s in f]);return h/h[0]
def big(N,b):
    """dual weights for a large Wilson coupling b (direct Fourier sum)"""
    f=np.arange(N);w=np.exp(b*(np.cos(2*np.pi*f/N)-1));h=np.array([(w*np.cos(2*np.pi*s*f/N)).sum() for s in f]);return h/h[0]
def Z(N,q,X,small,big,plane,one=1.):
    """sum over the 6 upper and 6 lower dual spins; small: snake bonds, big: all other bonds, plane: bonds through the plane"""
    n=6;d=(np.arange(N)[:,None]-np.arange(N)[None])%N;ob=isinstance(one,Fr)
    v=np.ones((N,)*n,dtype=object if ob else float)
    if ob:v=v*one
    ax=lambda a,*i:a.reshape([N if k in i else 1 for k in range(n)])
    for i in range(n):
        # outside faces: every cell has the top; sides: 2x3 cells have 2 or 1 lateral faces. one of them is the small one at the ends
        lat=2 if CELLS[i][1] in(0,2) else 1
        w=big**(lat+1) if i not in(0,5) else big**lat*small
        v=v*ax(w,i)
    for i,j in itertools.combinations(range(n),2):
        if abs(CELLS[i][0]-CELLS[j][0])+abs(CELLS[i][1]-CELLS[j][1])==1:v=v*ax((small if j==i+1 else big)[d],i,j)
    u=v
    for i in range(n):
        K=plane[(np.arange(N)[:,None]-np.arange(N)[None]+q*X[i])%N];u=np.moveaxis(np.tensordot(K,u,(1,i)),0,i)
    return (u*v).sum()
def D(N,q,*w,**k):
    z=[Z(N,q,X,*w,**k) for X in(U,C,A,B)];return z[0]*z[1]/(z[2]*z[3])
if __name__=="__main__":
    if sys.argv[1:]==["exact"]:
        t=lambda x:np.array([Fr(1),x,x*x,x],dtype=object)
        for s,b,p in((Fr(1,100),Fr(99,100),Fr(1,10**6)),(Fr(1,20),Fr(49,50),Fr(1,1000)),(Fr(1,10),Fr(9,10),Fr(1,100))):
            for q in(1,2):
                r=D(4,q,t(s),t(b),t(p),one=Fr(1))-1;print(f"Z4 charge {q}, tanh(beta/2) = {s} (snake), {b} (other), {p} (plane): W(AuB)W(AnB)/W(A)W(B) - 1 = {float(r):+.6e}  exact sign {'-' if r<0 else '+'}")
        t=Fr(1,1000);big=np.array([Fr(1)]*4,dtype=object);pl=np.array([Fr(1),Fr(1,10**12),Fr(1,10**24),Fr(1,10**12)],dtype=object)
        m=lambda r,p:(1+r)**(2*p)+(1-r)**(2*p)
        for r in(Fr(0),Fr(1,2),Fr(9,10),Fr(1),Fr(11,10),Fr(2),Fr(5)):
            x=D(4,2,np.array([Fr(1),t,r*t*t,t],dtype=object),big,pl,one=Fr(1))-1;print(f"Z4 charge 2, snake weights (1,t,rt^2,t), t=1/1000, r={r}: ratio-1 = {float(x):+.6e}, limit {float(m(r,2)**2/(m(r,1)*m(r,3))-1):+.6e}")
    else:
        for N,q in((3,1),(4,1),(4,2),(5,2),(6,3)):print(f"moderate couplings 0.3 / 40 / 0.02: N={N} q={q} D={math.log(D(N,q,wilson(N,.3),big(N,40.),wilson(N,.02))):+.6f}")
        print(" N q  limit      | snake beta=0.01, plane 1e-9, other infinite | snake 0.01, plane 1e-7, other 1000")
        for N in range(2,13):
            for q in range(1,N//2+1):
                l=math.log(M(N,q,2)**2/(M(N,q,1)*M(N,q,3)))
                r=[math.log(D(N,q,wilson(N,1e-2),wilson(N,None),wilson(N,1e-9))),math.log(D(N,q,wilson(N,1e-2),big(N,1e3),wilson(N,1e-7)))] if N<=8 else []
                print(f"{N:2d} {q}  {l:+.6f}  "+"  ".join("%+.6f"%x for x in r),flush=True)
