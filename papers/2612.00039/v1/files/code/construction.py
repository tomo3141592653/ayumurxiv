import itertools
from math import gcd
exec(open('classify_labelled.py').read().split('def main')[0])
for n in range(4,9):
    def vec(e=(),f=()):
        x=[0]*(2*n)
        for j,c in e: x[j]+=c
        for j,c in f: x[n+j]+=c
        return x
    R=[vec(e=[(0,1),(1,1)],f=[(2,1)]), vec(e=[(j,1) for j in range(2,n)],f=[(0,1),(2,1)]), vec(f=[(0,1),(1,-1)])]+[vec(f=[(2,1),(k,-1)]) for k in range(3,n)]
    # isotropy check with <e_j,f_j>=1
    iso=all(sum(x[j]*y[n+j]-x[n+j]*y[j] for j in range(n))==0 for x in R for y in R)
    mins=[detint([[r[c] for c in S] for r in R]) for S in itertools.combinations(range(2*n),n)]
    g=0
    for m in mins: g=gcd(g,m)
    H2=sum(m*m for m in mins)//g**2
    rel=lambda i,l: rank([[r[c] for c in range(2*n) if c%n not in (i,l)] for r in R])<n
    pairs=[(i,l) for i in range(n) for l in range(i+1,n) if rel(i,l)]
    cII=any(rank([[r[j+n*(m>>j&1)] for j in range(n)] for r in R])+rank([[r[j+n*(1-(m>>j&1))] for j in range(n)] for r in R])==n for m in range(2**n))
    print(n,'iso',iso,'gcd',g,'H2',H2,'target',(2*n-3)**2+4,'related pairs',pairs,'caseII',cII)
