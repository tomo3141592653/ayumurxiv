"""補題 I の証明のパラメータの段（v10 §3）が実数の尺度 x >= x0 で通るための閾値を確かめる。

    python v11_check_x0.py

論文（第11版）の補題 A.2 の場合 (III) の閾値: log log x ≥ 15.368… と log x ≥ 64。
"""
import math
from fractions import Fraction
e2=math.e**2
# (i) r <= 8 llx needed for P^r <= x^{1/2} when P <= P*(x)=exp(log x/(16 llx)); r < e2(llx+1)+2
llx0=(e2+2)/(8-e2); print("llx0 for P^r<=sqrt x:",llx0, "log x0 =",math.exp(llx0))
# (ii) E = log4 * (log x)^{-e2} + 4 x^{-1/2} <= 2 (log x)^{-7.3}: check at log x = Lx (use logs)
def ok(Lx):
    t1=math.log(math.log(4))-e2*math.log(Lx)
    t2=math.log(4)-Lx/2
    rhs=math.log(2)-7.3*math.log(Lx)
    return math.log(math.exp(t1-rhs)+math.exp(t2-rhs))<=0
bad=[Lx for Lx in [10**(k/10) for k in range(10,90)] if not ok(Lx)]
print("E-bound fails at log x in", (min(bad),max(bad)) if bad else None)
# (iii) S=sum_{p<P}1/p <= log log P + 1 for P>=P1: Rosser-Schoenfeld sum_{p<=x}1/p < llx + B + 1/log^2 x, B=0.26150
P1=5e8; print("B+1/log^2 P1 =",0.26150+1/math.log(P1)**2)
# (iv) |sum_{y<k<=4y}1/k - log 4| <= 1/y for real y>0, grid check
worst=0
for i in range(1,200001):
    y=i/1000
    s=sum(1/k for k in range(math.floor(y)+1, math.floor(4*y)+1))
    worst=max(worst,abs(s-math.log(4))*y)
print("max y*|sum-log4| on y in (0,200]:",worst)
