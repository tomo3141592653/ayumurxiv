"""4x1・1層: 各 beta で D<0 になる r の上限（多倍長の二分法、走査。証明ではない）と、4x1・2層 r=0 の beta_1 のまわりの厳密な符号"""
import sys
sys.path.insert(0,'../files')
from fractions import Fraction as Fr
import itertools, mpmath as mp
import allr, horizontal, sturm
mp.mp.dps=120
n=4; M=allr.table(4,1); K=16
Mv={}
def val(z,A,zf):
    if z not in Mv: Mv[z]=[[mp.polyval([int(c) for c in M[e][k].coeffs()][::-1] or [0],z) for k in range(K+1)] for e in range(16)]
    return sum((-1)**bin(e&A).count('1')*mp.fsum(Mv[z][e][k]*zf**k for k in range(K+1)) for e in range(16))
def neg(z,r,i,j,S):
    zf=z**r; v=lambda A:val(z,A,zf); return v(S|1<<i|1<<j)*v(S)<v(S|1<<i)*v(S|1<<j)
tr=[(i,j,S) for i in range(4) for j in range(i+1,4) for S in range(16) if not(S>>i&1 or S>>j&1)]
for b in ('0.1','0.2','0.4','0.7','0.9','1.0','1.1','1.2','1.3','1.4','1.5','1.6','1.7','1.75','1.8'):
    z=mp.exp(-mp.mpf(b)/2); best=(mp.mpf(0),None)
    for t in tr:
        if not neg(z,mp.mpf(10)**-12,*t): continue
        if best[1] and not neg(z,best[0],*t): continue
        lo,hi=mp.mpf(10)**-12,mp.mpf(1)/8
        for _ in range(45):
            m=mp.sqrt(lo*hi)
            if neg(z,m,*t): lo=m
            else: hi=m
        if lo>best[0]: best=(lo,t)
    e=1-z; print('beta',b,'r*=',mp.nstr(best[0],6),best[1],'r*/eps^4=',mp.nstr(best[0]/e**4,5),flush=True)
Z,_=horizontal.allZ(4,1,2,'0'); P=Z[13]*Z[4]-Z[5]*Z[12]
for b in (0.01,0.5,1.0,1.39634,1.39635,2,4,8):
    x=Fr(float(mp.exp(-b/2))).limit_denominator(10**9); print('4x1 2層 r=0 beta',b,'符号',sturm.sg(P,x))
