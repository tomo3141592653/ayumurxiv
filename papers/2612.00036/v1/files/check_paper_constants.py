"""pointprocess 論文（paper/paper.md）に出てくる数の定数を計算し直す。

各行は 論文の場所 / 主張 / 計算した値 / 合否 を出す。
使い方: .venv/bin/python code/check_paper_constants.py
"""
from math import e, exp, gamma, lgamma, log, pi, sqrt

from scipy.integrate import quad

rows = []


def chk(where, claim, value, ok):
    rows.append((where, claim, value, ok))


# 補題2.1: v=e^{-c/100} で b=(c! v)^{1/c}/c -> e^{-1.01}
for c in (200, 1000, 10000):
    b = exp((lgamma(c + 1) - c / 100) / c) / c
    chk("Lemma 2.1", f"b at v=e^(-c/100), c={c} (>1/3)", b, b > 1 / 3)
chk("Lemma 2.1", "e^-1.01", exp(-1.01), abs(exp(-1.01) - 0.364) < 5e-4)

# 補題3.1 step 2: 損失 u e^{c(u-1-log u)}、u=2^{-1/c}
for c in (100, 1000):
    u = 2 ** (-1 / c)
    loss = u * exp(c * (u - 1 - log(u)))
    chk("Lemma 3.1 step2", f"loss per point at u=2^(-1/c), c={c}", loss, abs(loss - 1) < 2 / c)
    chk("Lemma 3.1 step2", f"loss^(c/100), c={c} (O(1))", loss ** (c / 100), loss ** (c / 100) < 1.1)

# step 3: 等高線の因子 ∫(1+2s^2)^{-c/8} = 2^{-1/2}∫(1+s^2)^{-c/8}
for c in (100, 1000):
    a = quad(lambda s: (1 + 2 * s * s) ** (-c / 8), -50, 50, limit=400)[0]
    b = quad(lambda s: (1 + s * s) ** (-c / 8), -50, 50, limit=400)[0]
    chk("Lemma 3.1 step3", f"ratio of integrals, c={c} (=1/sqrt2)", a / b, abs(a / b - 1 / sqrt(2)) < 1e-6)
    Kc = exp(lgamma(c + 1) + c - c * log(c)) / (2 * pi) * b
    chk("Mehra K_c", f"K_c, c={c} (<2.1)", Kc, Kc < 2.1)
chk("Lemma 3.1 step3", "2.1/sqrt2 < 3", 2.1 / sqrt(2), 2.1 / sqrt(2) < 3)

# step 4: 指数
q1 = 0.5 - 15 / 16 * log(2) + log(96) / 100
chk("Lemma 3.1 step4", "q=1 exponent 1/2-(15/16)log2+(1/100)log96 (=-0.104)", q1, abs(q1 + 0.104) < 5e-4)
q2 = 0.5 - 2 * log(2) + log(12 * 2 ** 9) / 100
chk("Lemma 3.1 step4", "q=2 exponent 1/2-2log2+(1/100)log(12*2^9) (=-0.80)", q2, abs(q2 + 0.80) < 5e-3)
chk("Lemma 3.1 step4", "96 = 12*2^3", 12 * 2 ** 3, 12 * 2 ** 3 == 96)

# Remark
r1 = 0.5 - log(2)
chk("Remark", "log(e^(1/2)/2) (=-0.19)", r1, abs(r1 + 0.19) < 5e-3)
chk("Remark", "log(3/4) (=-0.29)", log(0.75), abs(log(0.75) + 0.29) < 5e-3)

# 定理A の三つの指数（T=10^{-3}c, K=c/100）
chk("Thm A", "-0.021+0.001 (=-0.020)", -0.021 + 1e-3, True)
chk("Thm A", "-0.09+1.5e-3 (=-0.0885)", -0.09 + 1.5e-3, abs(-0.09 + 1.5e-3 + 0.0885) < 1e-9)
base = 3 * e * 1e-3 / 0.02
chk("Thm A", "base 3e*10^-3/0.02 (=0.408)", base, abs(base - 0.408) < 5e-4)
chk("Thm A", "log(base)/100 (=-0.0090)", log(base) / 100, abs(log(base) / 100 + 0.0090) < 5e-5)
chk("Thm A", "v0<=c/100 => v0+T <= c/50", 1 / 100 + 1e-3, 1 / 100 + 1e-3 <= 1 / 50)

# 限界: q=1 の指数がゼロになる δ
d0 = (15 / 16 * log(2) - 0.5) / log(96)
chk("Limitations", "delta where q=1 exponent vanishes (>0.032)", d0, 0.032 < d0 < 0.033)
chk("Limitations", "e^(-0.009*100) (~0.4)", exp(-0.9), abs(exp(-0.9) - 0.4) < 0.01)

# 定理B 非対角
od = -log(13 / 9) / 16 + log(2.1) / 100
chk("Thm B class 2", "-(1/16)log(13/9)+(1/100)log2.1 (<=-0.0155)", od, od <= -0.0155)
nd = log(2.1) / 100 - (1 - 3 / 100) * log(2)
chk("Thm B class 3", "(1/100)log2.1-(1-3/100)log2", nd, nd < -0.6)

# 命題C: Chebyshev
for c in (10, 30):
    lam = 2 * c * c
    bound = lam / (lam - c * c) ** 2
    chk("Prop C", f"lam/(lam-c^2)^2 at T=4c^2, c={c} (<=2/c^2)", bound, bound <= 2 / c ** 2 + 1e-15)
chk("Prop C", "dim O(c,c)-dim O(c)xO(c) = c^2 (c=7)", 7 * 13 - 2 * 21, 7 * 13 - 2 * 21 == 49)

# 一点の強度: Beta(c/2,c/2) からの密度と f_Δ、CM (3.16) の形
for c, D, m in ((24, 30.0, 7), (101, 80.0, 33)):
    fD = exp(lgamma((c + 1) / 2) - lgamma(c / 2)) / (sqrt(pi) * D) * (1 - m * m / D / D) ** (c / 2 - 1)
    beta_dens = exp(lgamma(c) - 2 * lgamma(c / 2)) / (2 * D) * (0.25 * (1 - m * m / D / D)) ** (c / 2 - 1)
    chk("§5 one-point", f"Beta density = f_Delta, c={c}", beta_dens / fD, abs(beta_dens / fD - 1) < 1e-10)
    # f_Δ を s について [-Δ,Δ] で数値積分すると 1
    tot = quad(lambda s: exp(lgamma((c + 1) / 2) - lgamma(c / 2)) / (sqrt(pi) * D) * (1 - s * s / D / D) ** (c / 2 - 1), -D, D)[0]
    chk("§5 one-point", f"f_Delta integrates to 1, c={c}", tot, abs(tot - 1) < 1e-12)
    dvdD = exp(c * log(2 * pi) + (c - 1) * log(D) - lgamma(c))
    lhs = dvdD * fD
    rhs = 2 * exp(c * log(pi) + (c / 2 - 1) * log(D * D - m * m) - 2 * lgamma(c / 2))
    chk("§5 one-point", f"(dv/dDelta) f_Delta = 2 pi^c (D^2-m^2)^(c/2-1)/Gamma(c/2)^2, c={c}", lhs / rhs, abs(lhs / rhs - 1) < 1e-10)

# 序論: V(E)=E^c/c! ~ (e λ)^c/sqrt(2πc)
for c in (50, 400):
    lam = 0.7
    ratio = exp(c * log(lam * c) - lgamma(c + 1)) / ((e * lam) ** c / sqrt(2 * pi * c))
    chk("§1.1", f"E^c/c! vs (e lam)^c/sqrt(2 pi c), c={c}", ratio, abs(ratio - 1) < 1 / (10 * c) + 1e-3)

# §5 (5.2): Ramanujan 和 sum_q c_q(m) q^{-c} = σ_{1-c}(m)/ζ(c)（m=0 なら ζ(c-1)/ζ(c)）
from math import cos, gcd
from mpmath import mpf, zeta


def cq(q, m):
    return sum(cos(2 * pi * a * m / q) for a in range(q) if gcd(a, q) == 1)


for c in (6, 9):
    for m in (0, 1, 6, 12):
        lhs = sum(mpf(q) ** (-c) * cq(q, m) for q in range(1, 3000))
        rhs = zeta(c - 1) / zeta(c) if m == 0 else sum(mpf(d) ** (1 - c) for d in range(1, m + 1) if m % d == 0) / zeta(c)
        chk("§5 (5.2)", f"Ramanujan sum = S_c(m), c={c}, m={m}", float(lhs / rhs), abs(float(lhs / rhs) - 1) < 1e-10)

# §5 (5.4): 右辺の対数を r と b について最大にし、c で割る（大きな c で -0.022 を下回るか）
from math import lgamma as lg


def log_rhs54(c, b):
    j = int(c // 100)
    terms = []
    for r in range(2, j + 1):
        lb = lg(j + 1) - lg(r + 1) - lg(j - r + 1)
        terms.append(log(8) + lb + r * log(6.3 * b * c) - c / 16 * log(1 + 2 * b * b * r))
    mx = max(terms)
    return mx + log(sum(exp(t - mx) for t in terms))


for c in (1e6, 1e7):
    worst = max(log_rhs54(c, b) / c for b in (1 / 3, 0.5, 1, 2, 10, 100))
    chk("§5 (5.4)", f"max_b log(RHS)/c at c={c:.0e} (< -0.02)", worst, worst < -0.02)
chk("§5 (5.4)", "-(1/16)log(13/9) (=-0.023)", -log(13 / 9) / 16, abs(-log(13 / 9) / 16 + 0.023) < 5e-4)

bad = 0
for w, cl, v, ok in rows:
    print(f"{'OK ' if ok else 'NG '} {w:18s} {cl:70s} {v:.6g}")
    bad += not ok
print(f"\n{len(rows)} checks, {bad} failed")
