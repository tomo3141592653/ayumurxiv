"""Charge two in Z_4, action exp[beta cos(pi f/2)+gamma cos(pi f)] with gamma=alpha*beta, alpha<0. 3x2 plane, one layer each side, free boundary.
C = lower row, A = C + {i,k}, B = C + {j} (upper row i,k,j). Direct sum over dual spins (upper and lower layer summed exactly).
Prints [W2(AuB)W2(AnB)-W2(A)W2(B)]/(alpha beta)^15 , predicted limit 2, and D'."""
import itertools,mpmath as mp
mp.mp.dps=60
def u(al,be):
    w=[mp.e**(be*mp.cos(mp.pi*f/2)+al*be*mp.cos(mp.pi*f)) for f in range(4)]
    h=[w[0]+2*w[1]*mp.cos(mp.pi*s/2)+w[2]*(-1)**s for s in range(4)]
    return [x/h[0] for x in h]
cells=[(x,y) for y in(0,1) for x in(0,1,2)]
def V(u):   # weight of one layer: free boundary: outer faces and top to spin 0
    r={}
    for s in itertools.product(range(4),repeat=6):
        t=mp.mpf(1)
        for a,(x,y) in enumerate(cells):
            t*=u[s[a]]                                   # top
            t*=u[s[a]]                                   # side y (each cell has one outer y face)
            if x in(0,2):t*=u[s[a]]                      # side x
            if x<2:t*=u[(s[a]-s[a+1])%4]
            if y==0:t*=u[(s[a]-s[a+3])%4]
        r[s]=t
    return r
def Z(u,v,X):
    # sum_{s,s'} v(s)v(s') prod u(s-s'-2*1_X): apply one-site matrices
    f=dict(v)
    for a in range(6):
        c=2 if cells[a] in X else 0;g={}
        for s in f:g[s]=sum(f[s[:a]+(k,)+s[a+1:]]*u[(k-s[a]-c)%4] for k in range(4))
        f=g
    return sum(f[s]*v[s] for s in v)
C={(0,0),(1,0),(2,0)};A=C|{(0,1),(1,1)};B=C|{(2,1)}
for al in ('-1/2','-1/100','-3'):
    a=mp.mpf(al.split('/')[0])/(mp.mpf(al.split('/')[1]) if '/' in al else 1)
    for be in ('1e-2','1e-3','1e-5'):
        be=mp.mpf(be);uu=u(a,be);v=V(uu);z={k:Z(uu,v,X) for k,X in dict(AB=A|B,C=C,A=A,B=B,O=set()).items()}
        W={k:x/z['O'] for k,x in z.items()};n=W['AB']*W['C']-W['A']*W['B']
        print(al,mp.nstr(be,3),"diff/(alpha beta)^15",mp.nstr(n/(a*be)**15,8),"signs",{k:int(mp.sign(W[k])) for k in('AB','C','A','B')},"log-ratio/(6th power)",mp.nstr((n/(W['A']*W['B']))/(a*be)**6,8),flush=True)
