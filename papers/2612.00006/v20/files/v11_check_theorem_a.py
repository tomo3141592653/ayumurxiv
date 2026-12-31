"""定理 A の証明に出てくる不等式のうち、有限の n で計算できるものを確かめる。

証明では X >= P_1 = 5e8 なので、n <= 1e6 では √n より下に X を超える素数が無い。
ここでは X を小さくして（X = 1, 10, 100）同じ構成を作り、X によらない部分
（λ_a の組み立て、Ψ = 成功確率、(4)(5)(6)、停止回数のモーメント）を確かめる。
ω0 の代わりに一様な重み 1/n を使う（証明で使うのは ω0(m) <= c/n と
Σ_{v|m} ω0(m) <= c_R/v だけで、一様な重みもこの二つを満たす）。

    python v11_check_theorem_a.py 10000 100000 1000000
    python v11_check_theorem_a.py --mu 100000000   # μ の定数 A

論文（第11版）との記号の対応: μ → ϖ、A → A₀、H(m) → Γ(m)、h → ϑ、式 (2)→(A.2)、(4)→(A.3)、(5)→(A.5)、
(3)→(A.6)、(6)→(A.7)、(7)→(A.8)、(8)→(A.9)、(μ1)(μ2) → (A.ϖ)。
"""
import math
import sys

import numpy as np


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return np.nonzero(s)[0]


def mu_constants(xmax):
    """μ = Σ (log p/p) δ_{log p}。sup μ([0,u])/u と sup (μ([v,v+h]) − h) を xmax までで。"""
    ps = primes_upto(xmax).astype(np.float64)
    lp = np.log(ps)
    w = lp / ps
    cum = np.cumsum(w)
    # μ([0,u]) は u = log p で跳ぶ。比は跳んだ直後が最大
    ratio = cum / lp
    print(f"[mu] x<= {xmax:.0e}: sup mu([0,u])/u = {ratio.max():.4f} (at p={int(ps[ratio.argmax()])})")
    # μ([v,v+h]) − h の上限: 区間の左端を素数 p_i、右端を素数 p_j に取れば十分
    # sup_{i<=j} (cum_j − cum_{i-1}) − (lp_j − lp_i) = sup_j (cum_j − lp_j) + sup_{i<=j}(lp_i − cum_{i−1})
    a = cum - lp
    b = lp - np.concatenate(([0.0], cum[:-1]))
    best_b = np.maximum.accumulate(b)
    val = (a + best_b).max()
    print(f"[mu] x<= {xmax:.0e}: sup_(v,h) (mu([v,v+h]) - h) = {val:.4f}")
    # 以上から A = max(比, 1 + 差) で μ([0,u]) <= Au, μ([v,v+h]) <= A(1+h)
    print(f"[mu] A = {max(ratio.max(), 1 + val, val):.4f} works on this range")


def run(n, X):
    L = math.log(n)
    r = math.isqrt(n)  # √n の整数部。v <= √n ⇔ v <= r
    ps = [int(p) for p in primes_upto(r) if p > X]
    lpp = {p: math.log(p) for p in ps}
    # 状態 v（X を超える √n 以下の相異なる素数の積、v <= √n）と f(v)
    f = {1: 1.0}
    fac = {1: ()}
    frontier = [1]
    lam = {}
    lamfac = {}
    while frontier:
        nxt = []
        for v in frontier:
            fv = f[v]
            den = L - math.log(v)
            for p in ps:
                if v % p == 0:
                    continue
                w = fv * lpp[p] / den
                a = v * p
                if a <= r:
                    if a not in f:
                        f[a] = 0.0
                        fac[a] = fac[v] + (p,)
                        nxt.append(a)
                    f[a] += w
                else:
                    if a > n:
                        break  # ps は昇順。これより大きい p では a > n（a <= n は v,p <= √n から本来自動）
                    lam[a] = lam.get(a, 0.0) + w
                    lamfac[a] = fac[v] + (p,)
        # 同じ状態に別の順で着くので、全部の前の段を片付けてから次の段へ
        frontier = sorted(set(nxt))
    # 注意: 上の f の積み上げは段ごとに行うので、v に入る寄与はすべて前の段から来る
    psi = np.zeros(n + 1)
    for a, l in lam.items():
        psi[a::a] += l
    V = np.zeros(n + 1)
    S = np.zeros(n + 1)  # Σ_{v|m} f(v)/(L − log v)
    for v, fv in f.items():
        V[v::v] += fv
        S[v::v] += fv / (L - math.log(v))
    # D_n と H_X
    m = np.arange(n + 1)
    big = np.zeros(n + 1, dtype=bool)  # √n を超える素因数をもつ
    logR = np.zeros(n + 1)  # X を超える相異なる素因数の対数和
    for p in primes_upto(n):
        p = int(p)
        if p > r:
            big[p::p] = True
        if p > X:
            logR[p::p] += math.log(p)
    D = ~big
    D[0] = False
    H = L - logR
    idx = np.nonzero(D)[0]
    # 恒等式 1 − Ψ = H · Σ_{v|m} f(v)/(L − log v)（成功確率の二通りの計算）
    lhs = 1 - psi[idx]
    rhs = H[idx] * S[idx]
    err = np.abs(lhs - rhs).max()
    # (6): L(1 − Ψ) <= 2 H V
    viol6 = np.sum(L * (1 - psi[idx]) > 2 * H[idx] * V[idx] + 1e-9)
    ratio6 = (L * (1 - psi[idx]) / np.maximum(2 * H[idx] * V[idx], 1e-300)).max()
    print(f"n={n:.0e} X={X}: states={len(f)} rows a={len(lam)}  max Ψ on D_n={psi[idx].max():.6f}  "
          f"|1−Ψ − H·Σf/(L−log v)| <= {err:.2e}  (6) violations={viol6} max ratio={ratio6:.3f}")
    # (5): L² Σ_{L − log a <= h} λ_a/a / (1+h)²
    arr = np.array(sorted((L - math.log(a), l / a) for a, l in lam.items()))
    if len(arr):
        cs = np.cumsum(arr[:, 1])
        worst = 0.0
        for h in [0.05, 0.1, 0.2, 0.5, 1, 2, 3, 5, L / 2]:
            k = np.searchsorted(arr[:, 0], h, side="right")
            val = L * L * (cs[k - 1] if k else 0.0) / (1 + h) ** 2
            worst = max(worst, val)
        print(f"   (5) max_h L²·Σ_(w<=h) λ_a/a /(1+h)² = {worst:.3f};  Σ λ_a/a = {cs[-1]:.4f}")
    # (7) を一様な重みで: (1/n) Σ_{D_n} H^4（X に依存）と (1/n) Σ V^4 と E[T^4] の上界
    h4 = np.sum(H[idx] ** 4) / n
    v4 = np.sum(V[idx] ** 4) / n
    # (1/n)Σ_m P_m(E_j) = Σ_{v, ω(v)=j} f(v)⌊n/v⌋/n
    byj = {}
    for v, fv in f.items():
        j = len(fac[v])
        byj[j] = byj.get(j, 0.0) + fv * (n // v) / n
    t4 = sum(4 * (j + 1) ** 3 * pj for j, pj in byj.items())
    print(f"   (7) (1/n)Σ H^4 = {h4:.2f}  (1/n)Σ V^4 = {v4:.4f}  (1/n)Σ E[T^4] <= {t4:.3f}  "
          f"(1/n)ΣP(E_j) = " + ", ".join(f"{j}:{byj[j]:.3g}" for j in sorted(byj)))
    # (7a) の Euler 積: (1/n) Σ_{m<=n} M_X(m)^{1/2} <= Π_{p<=X}(1+p^{-1/2}) Π_{p>X}(1+p^{-3/2})
    MX = np.exp(np.log(np.maximum(m, 1)) - logR)
    lhs7 = np.sum(np.sqrt(MX[1:])) / n
    pr = primes_upto(max(n, 10))
    bound = np.prod([1 + p ** -0.5 if p <= X else 1 + p ** -1.5 for p in pr.astype(float)])
    print(f"   (7a) (1/n)Σ M_X^(1/2) = {lhs7:.3f} <= Euler product {bound:.3f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--mu":
        mu_constants(int(float(args[1])))
        sys.exit()
    for s in args:
        n = int(float(s))
        for X in (1, 10, 100):
            run(n, X)
