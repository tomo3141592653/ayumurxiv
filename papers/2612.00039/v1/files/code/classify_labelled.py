import sys, itertools
from fractions import Fraction as Fr
from math import gcd, comb
from collections import Counter, defaultdict
def rref(M):
    M=[[Fr(x) for x in r] for r in M]; R=len(M); C=len(M[0]); piv=0; pc=[]
    for c in range(C):
        p=next((i for i in range(piv,R) if M[i][c]!=0),None)
        if p is None: continue
        M[piv],M[p]=M[p],M[piv]; a=M[piv][c]; M[piv]=[x/a for x in M[piv]]
        for i in range(R):
            if i!=piv and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[piv])]
        pc.append(c); piv+=1
        if piv==R: break
    return M[:piv],pc
def rank(M): return len(rref(M)[0]) if M and M[0] else 0
def detint(M):
    m=len(M)
    if m==0: return 1
    a=[[Fr(x) for x in r] for r in M]; d=Fr(1)
    for c in range(m):
        p=next((i for i in range(c,m) if a[i][c]!=0),None)
        if p is None: return 0
        if p!=c: a[c],a[p]=a[p],a[c]; d=-d
        d*=a[c][c]
        for i in range(c+1,m):
            f=a[i][c]/a[c][c]
            if f: a[i]=[x-f*y for x,y in zip(a[i],a[c])]
    assert d.denominator==1; return int(d)
def primitive_basis(rows,n):
    # Q-basis -> integer primitive basis: lattice = span_Q(rows) ∩ Z^{2n}; use RREF and kernel-free method:
    E,pc=rref(rows); 
    # integer points: x = y E with y such that x integral; y_i = x_{pc_i}. So lattice ≅ {y in Z^n : y E integral}.
    # build via HNF on dual: find basis of {y in Z^n: yE in Z^{2n}} by scaling
    den=1
    for r in E:
        for x in r: den=den*x.denominator//gcd(den,x.denominator)
    Ei=[[int(x*den) for x in r] for r in E]
    # y in Z^n with y Ei ≡ 0 mod den : solve by brute lattice reduction (small den)
    # lattice Λ = {y : y Ei ≡ 0 (mod den)} contains den Z^n; generators: den*e_i plus solutions mod den
    gens=[[den if i==j else 0 for j in range(len(E))] for i in range(len(E))]
    for y in itertools.product(range(den),repeat=len(E)):
        if all(sum(y[i]*Ei[i][c] for i in range(len(E)))%den==0 for c in range(2*n)) and any(y): gens.append(list(y))
    # HNF reduce gens to basis
    B=hnf(gens)
    return [[sum(Fr(b[i])*E[i][c] for i in range(len(E))) for c in range(2*n)] for b in B]
def hnf(G):
    G=[r[:] for r in G]; m=len(G[0]); out=[]
    for c in range(m):
        while True:
            nz=[r for r in G if r[c]!=0]
            if len(nz)<=1: break
            nz.sort(key=lambda r:abs(r[c])); p=nz[0]
            for r in G:
                if r is not p and r[c]!=0:
                    q=r[c]//p[c]
                    for j in range(m): r[j]-=q*p[j]
        nz=[r for r in G if r[c]!=0]
        if nz: out.append(nz[0]); G=[r for r in G if r is not nz[0]]
    return out
def main(fn,n,cap):
    E=list(range(n)); F=list(range(n,2*n))  # columns: e_1..e_n, f_1..f_n
    lattices={}
    nT=0; Ts={}
    for line in open(fn):
        a=list(map(int,line.split())); k,h2c=a[0],a[1]; T=[a[2+i*n:2+(i+1)*n] for i in range(n)]; nT+=1
        rows=[[k*(i==j) for j in range(n)]+T[i] for i in range(n)]
        for A in range(2**n):
            R=[]
            for r in rows:
                x=r[:]
                for j in range(n):
                    if A>>j&1: x[j],x[n+j]=-r[n+j],r[j]   # J: e->f, f->-e  (coords (xe,xf)->(-xf,xe))
                R.append(x)
            Rr,_=rref(R); key=tuple(tuple(v) for v in Rr)
            lattices.setdefault(key,[]).append(nT)
        Ts[nT]=(rows,k,h2c)
    print('labelled T lines',nT,'distinct lattices',len(lattices))
    tab=Counter(); detail=Counter()
    attr={}
    for idx,(R,k,h2c) in Ts.items():
        # integer basis R spans Q-space; primitive Plücker: all maximal minors / gcd
        mins=[detint([[r[c] for c in S] for r in R]) for S in itertools.combinations(range(2*n),n)]
        g=0
        for m in mins: g=gcd(g,m)
        H2=sum(m*m for m in mins)//(g*g); assert sum(m*m for m in mins)%(g*g)==0
        assert H2==h2c,(H2,h2c)
        # relation classes
        def rel(i,l):
            other=[c for c in range(2*n) if c%n not in (i,l)]
            return rank([[r[c] for c in other] for r in R])<n
        par=list(range(n))
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for i in range(n):
            for l in range(i+1,n):
                if rel(i,l): par[f(i)]=f(l)
        cls=Counter(f(i) for i in range(n)); sizes=tuple(sorted(cls.values()))
        # check transitivity
        for i in range(n):
            for l in range(i+1,n):
                assert rel(i,l)==(f(i)==f(l))
        # indecomposable: no nontrivial A with rank(L∩V_A)+rank(L∩V_Ac)=n
        def rk_in(Z):
            other=[c for c in range(2*n) if c%n not in Z]
            return n-rank([[r[c] for c in other] for r in R]) if other else n
        dec=any(rk_in([j for j in range(n) if A>>j&1])+rk_in([j for j in range(n) if not A>>j&1])==n for A in range(1,2**(n-1)))
        # matroid: case II iff some transversal C with rank(C)+rank(tauC)=n
        cII=any(rank([[r[j+n*(m>>j&1)] for j in range(n)] for r in R])+rank([[r[j+n*(1-(m>>j&1))] for j in range(n)] for r in R])==n for m in range(2**n))
        attr[idx]=(H2,sizes,'II' if cII else 'I','DEC' if dec else 'indec')
    for key,ids in lattices.items():
        av={attr[i] for i in ids}; assert len(av)==1
        a=av.pop(); tab[a[0]]+=1; detail[a]+=1
    for h in sorted(tab): print('H2',h,'lattices',tab[h])
    for d in sorted(detail): print(d,detail[d])
main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
