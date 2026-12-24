"""κ/σ の下限（等角凹性 + 強劣加法性）と、それを達成する関数の確認。
F(u)=√u a(θ), u=tan²(θ/4) が凸、a''+a'/sinθ>=0（Casini–Huerta）、a≈σ(π-θ)²（θ→π）、a≈κ/θ（θ→0）。
候補: θ>=θ* で a=-8σ ln sin(θ/2)、θ<θ* で F が接線（1次式）。"""
from mpmath import mp, mpf, tan, sin, cos, log, findroot, pi, diff, linspace
mp.dps = 30
g = lambda x: 16*tan(x/2)*(cos(x)-log(sin(x)))
xs = findroot(lambda x: diff(g, x), mpf('0.7'))
print("x* =", xs, " θ* =", 2*xs, " κ/σ >=", g(xs), " π³/6 =", pi**3/6)
print("最大の確認:", max(g(mpf(k)*pi/2/2000) for k in range(1, 2000)))
amin = lambda t: -8*log(sin(t/2))
F = lambda u: mp.sqrt(u)*amin(4*mp.atan(mp.sqrt(u)))
us = tan(xs/2)**2
c0, c1 = F(us)-us*diff(F, us), -diff(F, us)
print("接線: c0*4 =", 4*c0, " c1 =", c1)
line = lambda t: c0/tan(t/4)-c1*tan(t/4)
ssa = lambda a, t: diff(a, t, 2)+diff(a, t)/sin(t)
ts = 2*xs
print("接線の側で強劣加法性 min a''+a'/sinθ:", mp.nstr(min(ssa(line, ts*k/400) for k in range(4, 401)), 8))
print("a_min の側で F'' の最小:", mp.nstr(min(diff(F, us+(1-us)*mpf(k)/200, 2) for k in range(0, 200)), 8))
