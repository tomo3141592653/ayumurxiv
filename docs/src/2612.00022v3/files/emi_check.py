"""広がった相互情報量の模型 a=1+(π-θ)cotθ で F(u)=√u a が凸かどうか、κ/σ の値"""
from mpmath import mp, mpf, cot, pi, sqrt, atan, diff, nstr
mp.dps = 30
F = lambda u: sqrt(u)*(1+(pi-4*atan(sqrt(u)))*cot(4*atan(sqrt(u))))
print("F'' の最小:", nstr(min(diff(F, mpf(k)/400, 2) for k in range(1, 399)), 8), " κ/σ = 3π =", nstr(3*pi, 8))
