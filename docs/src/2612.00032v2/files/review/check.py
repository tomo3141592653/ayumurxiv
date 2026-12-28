"""Referee's own checks (does not import files/). Usage: check.py"""
import itertools,numpy as np
from collections import defaultdict
def solve_lift(S,ell,bd):
    """signs on S with boundary ell mod 4? GF(2) elimination on r: sum c_p + 2 sum r_p = ell"""
    S=list(S);rows=defaultdict(int);c=defaultdict(int)
    for k,p in enumerate(S):
        for e,v in bd(p):c[e]+=v;rows[e]^=1<<k
    for e,v in ell.items():c[e]-=v
    M=[]
    for e in set(c)|set(rows):
        v=c[e]%4;assert v%2==0,"not closed";M.append(rows[e]|((v//2)<<len(S)))
    piv={}
    for r in M:
        while r&((1<<len(S))-1):
            b=(r&-r).bit_length()-1
            if b in piv:r^=piv[b]
            else:piv[b]=r;break
        else:
            if r:return False
    return True
def torus_bd(L,star=False):
    """boundary on the periodic lattice; star: C* conditions, a link carried over the seam is conjugated"""
    def link(x,i):
        w=sum(a//l for a,l in zip(x,L));return (tuple(a%l for a,l in zip(x,L)),i),(-1)**w if star else 1
    def bd(p):
        x,i,j=p;a=list(x);a[i]+=1;b=list(x);b[j]+=1;o=[]
        for y,k,s in((x,i,1),(tuple(a),j,1),(tuple(b),i,-1),(x,j,-1)):
            e,g=link(y,k);o.append((e,s*g))
        return o
    return bd
def cube(c,L):
    o=[]
    for i,j in((0,1),(0,2),(1,2)):
        k=3-i-j;d=list(c);d[k]+=1;o+=[(tuple(t%l for t,l in zip(c,L)),i,j),(tuple(t%l for t,l in zip(d,L)),i,j)]
    return o
def xor(S,Q,L):
    S=set(S)
    for c in Q:
        for p in cube(c,L):S^={p}
    return S
print("== (Q2) two planes z=0 and x=0 + cubes (0,0,0),(-1,1,0): area L2(L1+L3)+4, lift?")
bad=0
for L in itertools.product(range(2,7),repeat=3):
    S={((x,y,0),0,1) for x in range(L[0]) for y in range(L[1])}|{((0,y,z),1,2) for y in range(L[1]) for z in range(L[2])}
    assert solve_lift(S,{},torus_bd(L));assert solve_lift(xor(S,[(0,0,0)],L),{},torus_bd(L))
    T=xor(S,[(0,0,0),(-1,1,0)],L)
    if len(T)!=L[1]*(L[0]+L[2])+4 or solve_lift(T,{},torus_bd(L)):bad+=1
print("125 lattices, failures",bad)
print("== C* boundary conditions: the plane z=0 alone has no lift; column boundary has none")
for L in((2,2,2),(3,3,3),(4,4,4),(5,5,5)):
    b=torus_bd(L,True);S={((x,y,0),0,1) for x in range(L[0]) for y in range(L[1])};print(L,"plane:",solve_lift(S,{},b),"column:",solve_lift(xor(set(),[(0,0,z) for z in range(L[2])],L),{},b),"one cube:",solve_lift(xor(set(),[(L[0]-1,)*3],L),{},b))
print("== C*, two-dimensional 2x2 lattice, direct sum over link variables")
def direct(L,N,beta,star):
    ls=[((x,y),i) for x in range(L[0]) for y in range(L[1]) for i in(0,1)];ix={l:k for k,l in enumerate(ls)};b=torus_bd(L,star)
    th=np.array(list(itertools.product(range(N),repeat=len(ls))));E=np.zeros(len(th))
    for x in range(L[0]):
        for y in range(L[1]):
            E+=np.cos(2*np.pi/N*sum(s*th[:,ix[e]] for e,s in b(((x,y),0,1))))
    return np.exp(beta*E).mean()/np.cosh(beta/2 if N==4 else beta)**(L[0]*L[1]*(2 if N==4 else 1))
for be in(.5,1.,2.):
    t=np.tanh(be/2);print("beta",be,"periodic Z4/Z2^2-1 = %.2e"%(direct((2,2),4,be,0)/direct((2,2),2,be/2,0)**2-1)," C*: Z4 %.8f  Z2^2 %.8f  (1+t^8 %.8f, (1+t^4)^2 %.8f)"%(direct((2,2),4,be,1),direct((2,2),2,be/2,1)**2,1+t**8,(1+t**4)**2))
# ---- boxes, dual sums
class Box:
    def __init__(s,n):
        s.n=n;s.cubes=list(itertools.product(*map(range,n)));s.id={c:k for k,c in enumerate(s.cubes)};s.P=[]
        for k in range(3):
            for x in itertools.product(*[range(n[i]+(i==k)) for i in range(3)]):
                lo=list(x);lo[k]-=1;s.P.append((x,k,s.id.get(tuple(lo)),s.id.get(tuple(x))))   # below, above
    def W(s,N,A,t,off=()):
        """A: {(x,k):+-1} spanning chain; t=tanh; off: plaquettes with zero coupling"""
        u=np.array([1,t]) if N==2 else np.array([1,t,t*t,t]);m=len(s.cubes)
        def Z(A):
            r=np.zeros((1,)*m);r=np.ones((N,)*m)
            g=np.arange(N)
            for x,k,a,b in s.P:
                w=np.array([1.]+[0]*(N-1)) if (x,k) in off else u
                q=A.get((x,k),0)
                if a is None or b is None:
                    v=w[((g if a is None else -g)-q)%N];sh=[1]*m;sh[b if a is None else a]=N;r*=v.reshape(sh)
                else:
                    M=w[(g[None,:]-g[:,None]-q)%N]     # index [a][b]
                    if a>b:M=M.T
                    sh=[1]*m;sh[a]=N;sh[b]=N;r*=M.reshape(sh)
            return r.sum()
        return Z(A)/Z({})
print("== equality for loops on the surface that are NOT in one face (box 2x2x2); outward orientation")
B=Box((2,2,2));t=np.tanh(.5)
def out(x,k):return ((x,k),1 if x[k]==B.n[k] else -1)
for name,cells in(("two cells around an edge",[((0,0,2),2),((0,0,1),1)]),("three cells at a corner",[((0,0,2),2),((0,0,1),1),((0,0,1),0)]),("five cells, three faces",[((0,0,2),2),((1,0,2),2),((0,0,1),1),((0,0,1),0),((0,1,1),0)])):
    A=dict(out(*c) for c in cells);print(name,"Z4 %.13f Z2 %.13f"%(B.W(4,A,t),B.W(2,A,t)))
print("== string tension: W4_full(l) >= W4_half(l) = W2_half(l) >= W2_half(l_h) t^(h|l|)")
# plane z=2, one layer above and two below, h=1
B=Box((2,2,3))
ok=True
for cells,per in(([(0,0)],4),([(0,0),(0,1)],6),([(0,0),(1,0),(0,1)],8),([(0,0),(1,0),(0,1),(1,1)],8)):
    for be in(.3,1.,2.,4.):
        t=np.tanh(be/2);A={((x,y,2),2):1 for x,y in cells};Ah={((x,y,1),2):1 for x,y in cells}
        off={(x,k) for x,k,a,b in B.P if (k==2 and x[2]==3) or (k<2 and x[2]==2)}
        f=B.W(4,A,t);h4=B.W(4,A,t,off);h2=B.W(2,A,t,off);d=B.W(2,Ah,t,off)*t**per;g=B.W(2,A,t)
        ok&=g>=f-1e-13 and f>=h4-1e-13 and abs(h4/h2-1)<1e-12 and h2>=d-1e-13
        if be in(1.,2.):print(len(cells),"cells beta",be,"W2 %.7f >= W4 %.7f >= half %.7f = %.7f >= %.7f"%(g,f,h4,h2,d))
print("chain of inequalities holds in all cases:",ok)
