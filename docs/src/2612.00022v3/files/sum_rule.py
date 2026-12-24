"""和則 κ/σ − M = Δ_SSA + Δ_conv を、広がった相互情報量の模型 (EMI) と Einstein 重力で確かめる。
Δ_SSA = (4 tan(α/2)/σ) ∫_θ0^π tan(ψ/2) [cos α + log(sin(ψ/2)/sin α)] S(ψ) dψ,  S = a'' + a'/sin
Δ_conv = (4/σ) ∫_0^u0 t F''(t) dt,  F = √u a, u = tan²(θ/4),  α = θ0/2。
θ0 = θ* のとき m(θ0) = M = 7.0364…"""
from mpmath import mp, mpf, quad, sqrt, pi, tan, sin, cos, log, cot, atan, diff, findroot, lambertw, asin, gamma, nstr
mp.dps = 25
al_s = asin(sqrt(lambertw(2)/2)); th_s = 2*al_s
m = lambda al: 16*tan(al/2)*(cos(al)-log(sin(al)))
M = m(al_s)
print("θ* =", nstr(th_s, 10), " M =", nstr(M, 12))

def decompose(a, da, sigma, kappa, th0):
    """積分を使わない形（端の値だけ）。"""
    al = th0/2
    g = -tan(al)*da(th0)
    ssa = 4*tan(al/2)*(a(th0)/2 + cos(al)*g)/sigma - m(al)
    conv = kappa/sigma - 4*tan(al/2)*(a(th0)/2 + cos(al)*g)/sigma
    return ssa, conv

# --- EMI: a = 1 + (π−θ) cot θ, σ = 1/3, κ = π
a = lambda t: 1+(pi-t)*cot(t)
da = lambda t: -cot(t)-(pi-t)/sin(t)**2
d2a = lambda t: 2/sin(t)**2 + 2*(pi-t)*cos(t)/sin(t)**3
S = lambda t: d2a(t)+da(t)/sin(t)
sig, kap = mpf(1)/3, pi
for th0 in (th_s, pi/2, mpf(1)):
    al = th0/2; u0 = tan(th0/4)**2
    ssa_i = 4*tan(al/2)/sig*quad(lambda p: tan(p/2)*(cos(al)+log(sin(p/2)/sin(al)))*S(p), [th0, (th0+pi)/2, pi-mpf(10)**-4])  # 端 10^-4 は被積分関数 O(π−ψ) なので 10^-8 以下
    F = lambda u: sqrt(u)*a(4*atan(sqrt(u)))
    conv_i = 4/sig*quad(lambda t: t*diff(F, t, 2), [mpf(10)**-12, u0/10, u0])
    ssa, conv = decompose(a, da, sig, kap, th0)
    print("EMI θ0=%s: m=%s  Δ_SSA 積分=%s 端の値=%s | Δ_conv 積分=%s 端の値=%s | 和=%s  κ/σ=%s" % (
        nstr(th0,6), nstr(m(al),8), nstr(ssa_i,10), nstr(ssa,10), nstr(conv_i,8), nstr(conv,8), nstr(m(al)+ssa+conv,10), nstr(kap/sig,10)))

# --- Einstein 重力: h0 で媒介変数表示（conformal_concavity.py と同じ式）
def pt(h):
    def f(s, which):
        Sn = sin(s); x = h*Sn; R = sqrt((1+x*x)*(1+Sn*Sn*(1+h*h))/(1+h*h))
        if which == 0: return h*Sn*Sn/R
        return (h*Sn*Sn/R)*((1+x*x)*h*h/(x*x*sqrt(1+h*h)))/(x*x) - h*cos(s)/(x*x)
    th = 2*quad(lambda s: f(s, 0), [0, pi/4, pi/2])
    aa = 2*(1/h - quad(lambda s: f(s, 1), [mpf(10)**-6, pi/8, pi/4, pi/2]))
    return th, aa
mp.dps = 20
# σ と κ を数値で: 大きい h0 で θ→π、小さい h0 で θ→0
tb, ab = pt(mpf(200)); t2_, a2_ = pt(mpf(400)); s1 = ab/(pi-tb)**2; s2 = a2_/(pi-t2_)**2; sigG = s2 + (s2-s1)/3  # 誤差 O((π−θ)²) を外挿
ts, as_ = pt(mpf(10)**-3); kapG = ts*as_
print("重力: σ≈", nstr(sigG, 8), " κ≈", nstr(kapG, 8), " κ/σ≈", nstr(kapG/sigG, 8), " 4Γ(3/4)^4 =", nstr(4*gamma(mpf(3)/4)**4, 8))
def at_theta(th0):
    h = findroot(lambda h: pt(h)[0]-th0, mpf(1))
    e = mpf(10)**-5
    t1, a1 = pt(h*(1-e)); t2, a2 = pt(h*(1+e))
    return pt(h)[1], (a2-a1)/(t2-t1), h
for th0 in (th_s, pi/2, mpf(1)):
    a0, d0, h = at_theta(th0)
    al = th0/2
    core = 4*tan(al/2)*(a0/2 + cos(al)*(-tan(al)*d0))/sigG
    print("重力 θ0=%s (h0=%s): m=%s Δ_SSA=%s Δ_conv=%s 和=%s  [a'·h0²/√(1+h0²)=%s]" % (
        nstr(th0,6), nstr(h,6), nstr(m(al),8), nstr(core-m(al),7), nstr(kapG/sigG-core,7), nstr(kapG/sigG,8), nstr(d0*h*h/sqrt(1+h*h),8)))

# --- 安定性: 0 ≤ a − σ a_opt ≤ σΔ(1+u/u*)/(4 tan(θ/4)) (θ<θ*)、≤ σΔ/(2 tan(θ*/4)) (θ≥θ*) を EMI と重力で見る
mp.dps = 20
a0 = lambda t: -8*log(sin(t/2))
F0 = lambda u: sqrt(u)*a0(4*atan(sqrt(u)))
us = tan(th_s/4)**2
c1 = -diff(F0, us); c0 = M/4
def aopt(t):
    if t >= th_s: return a0(t)
    tt = tan(t/4); return c0/tt - c1*tt
print("c0 =", nstr(c0, 8), " c1 =", nstr(c1, 8), " F0''(u*) =", nstr(diff(F0, us, 2), 5), " F0'''(u*) =", nstr(diff(F0, us, 3), 8))
aE = lambda t: 1+(pi-t)*cot(t)
DE = 3*pi - M
rows = []
for th in [mpf(x)/10 for x in (mpf('0.1'), 1, 3, 6, 10, 14, 18, 22, 26, 30)]:
    devE = aE(th)/sig - aopt(th); bd = (1+tan(th/4)**2/us)/(4*tan(th/4)) if th < th_s else 1/(2*tan(th_s/4))
    aG = pt(findroot(lambda h: pt(h)[0]-th, mpf(1) if th > mpf('0.5') else th*mpf('0.7')))[1]/sigG
    devG = aG - aopt(th)
    rows.append((th, devE/(DE*bd), devG/((kapG/sigG-M)*bd)))
    print("θ=%s  EMI: (a/σ−a_opt)/(上界)=%s   重力: %s" % (nstr(th,3), nstr(rows[-1][1],5), nstr(rows[-1][2],5)))
assert all(0 <= r[1] <= 1 and 0 <= r[2] <= 1 for r in rows)

# --- 重力での独立な確認（査読の指摘）: a' = −√(1+h0²)/h0² を使い、
# (i) a(θ0) = ∫_θ0^π g cot(ψ/2) dψ（面積の積分で求めた a と、保存量から作った g の積分を比べる。(14) の元の式）
# (ii) 4(F−uF')/σ が u→0 で 4Γ(3/4)^4 に近づく（(15) の左辺）
mp.dps = 15
pE = lambda h: sqrt(1+h*h)/(h*h)
def integrand(h):
    th = pt(h)[0]; dth = diff(lambda x: pt(x)[0], h, h=h*mpf(10)**-4)
    return tan(th/2)*pE(h)/tan(th/2)*dth      # g cot(ψ/2) dψ = p(h) θ'(h) dh
hstar = at_theta(th_s)[2]
lhs = pt(hstar)[1]
rhs = quad(integrand, [hstar, 3, 10, 40, 200]) + pE(200)*(pi-pt(mpf(200))[0])/2   # 尾: p θ' ≈ 一定×h^-3
print("重力 (i): a(θ*) =", nstr(lhs, 9), "  ∫ g cot =", nstr(rhs, 9))
for h in (mpf(10)**-2, mpf(10)**-3):
    th, aa = pt(h)
    print("重力 (ii): h0=%s  4(F−uF')/σ = %s" % (nstr(h, 3), nstr(4*tan(th/4)*(aa/2+sin(th/2)*pE(h))*2*pi, 11)))
print("EMI: 格子 400 点での S の最小 =", nstr(min(S(pi*k/400) for k in range(1, 400)), 5))
