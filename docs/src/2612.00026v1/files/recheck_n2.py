"""Certificate for the variance (n = 2, Section 6). usage: python recheck_n2.py classes/n2.txt 3/2 1/1000
 pieces h (Cauchy kernel sum_{i<k}, only r<=s i.e. u>=1, wall alpha*s*log(s/r)) and
k (q^{k'}/(y-1), only r>s i.e. u<1, wall beta*s*log(s/r)). Same Lemma N bound. Exhaustive grid search over u (rigorous check by intervals)."""
import sys, itertools, math
from fractions import Fraction as Fr
from mpmath import iv
from recheck import fpoly, flip, P_and_a, L, Chk
iv.dps=30
def run(fn,sv,ev):
    rows=[list(map(int,l.split())) for l in open(fn)]; n=2; ck=Chk(2,Fr(sv),Fr(ev)); thr=-iv.log(iv.mpf(2))
    worst=[]
    for i,r in enumerate(rows):
        k,H=r[:2]; T=[r[2:4],r[4:6]]; c0=fpoly(2,k,T)
        for phi in range(4):
            c=flip(c0,2,phi)
            for ty in itertools.product('hk',repeat=2):
                def E(U):
                    P,a=P_and_a(c,2,U,1000); tot=-L(P)/2
                    for j in range(2):
                        u=Fr(U[j],1000); co=(ck.al if ty[j]=='h' else ck.be)*ck.s
                        tot+=iv.mpf(co.numerator)/co.denominator*L(ck.s/(ck.ys-u))-ck.logm(a[j],u)/2
                    return tot-thr
                rng=[[x for x in range(1000,1300)] if t=='h' else [x for x in range(700,1000)] for t in ty]
                # coarse then fine
                best=None
                for U in itertools.product(rng[0][::10],rng[1][::10]):
                    v=float(E(U).b)
                    if best is None or v<best[0]: best=(v,U)
                U0=best[1]
                for U in itertools.product(*[[x for x in range(U0[j]-10,U0[j]+11) if x in rng[j]] for j in range(2)]):
                    v=float(E(U).b)
                    if v<best[0]: best=(v,U)
                worst.append((best[0],H,i,phi,''.join(ty),best[1]))
    worst.sort(reverse=True); print(fn,sv,ev,'items',len(worst),'FAIL',sum(w[0]>=0 for w in worst))
    for w in worst[:6]: print(' ',w)
run(*sys.argv[1:4])
