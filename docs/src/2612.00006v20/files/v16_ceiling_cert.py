"""定理 U（分数緩和の値 1 − L_*(n) の上からの評価）の証明書を作って厳密に確かめる。

P = 小さい素数の組、K ≤ (P に無い最小の素数)。P-smooth 数 s と K·s を区切りにした v の区間 [b0, b1) ごとに、
窓 W = {P-smooth s : s ≤ b0, K·s ≥ b1}（＝区間の全部の v で {s : v/K < s ≤ v}）の上の線形計画
    h_W = max Σ_{s∈W} ĝ(s)/s,   Σ_{s | σ, s ∈ W} ĝ(s) ≤ 1  (σ ∈ W),  ĝ ≥ 0
を浮動小数で解き、ĝ を 2^-40 の整数倍に切り下げて、制約を整数で厳密に確かめる（値は有理数で厳密に足す）。
出力: mass_low ≤ Σ_区間 h_W·(log²b1 − log²b0)/2 の厳密な下界と、
      c = γ + Σ_{p∈P} log p/(p−1) − D_P·mass_low の上界（対数は mpmath.iv の区間演算）。
使い方: python ceiling_cert.py K Vmax P(例 2,3,5,7)
# no-test: 証明書の検算そのもの
"""
import sys, math, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from mpmath import iv, mp

iv.prec = 100
mp.prec = 200                # 区間の端点（100 bit）を mp に移すときに丸めないため
U = 40                       # g の単位 2^-U
SH = 80                      # 質量の単位 2^-SH

def smooth(P, vmax):
    out = [1]
    for p in P:
        new = []
        for s in out:
            q = s
            while q <= vmax:
                new.append(q); q *= p
        out = new
    return sorted(out)

def log_low(fr, unit):
    """log(fr) の下界を 2^-unit の整数倍（整数で返す）。"""
    x = iv.log(iv.mpf(fr.numerator) / iv.mpf(fr.denominator))
    return int(mp.floor(mp.mpf(x.a) * 2 ** unit)) - 1

def main(K, Vmax, P, verbose=True, hW=None):
    primes = [q for q in range(2, 200) if all(q % d for d in range(2, q))]
    if not (P == primes[:len(P)] and len(P) >= 1 and 2 <= K <= primes[len(P)]):
        raise SystemExit("P は小さい順の素数の頭から（1 個以上）、K は 2 以上で P に無い最小の素数以下")
    S = smooth(P, Vmax)
    B = sorted(set(S + [K * s for s in S if K * s <= Vmax] + [Vmax]))
    mass = 0            # 2^-SH 単位の整数（下界）
    nlp = 0; t0 = time.time()
    for b0, b1 in zip(B[:-1], B[1:]):
        W = [s for s in S if s <= b0 and K * s >= b1]
        if not W: continue
        idx = {s: i for i, s in enumerate(W)}
        A = np.zeros((len(W), len(W)))
        divs = []
        for i, sig in enumerate(W):
            d = [idx[s] for s in W if s <= sig and sig % s == 0]
            divs.append(d); A[i, d] = 1.0
        cvec = np.array([1.0 / s for s in W])
        # 右辺は全部 log v なので g = (log v)·ĝ、ĝ は右辺 1 の線形計画の解。区間の中で H(v) = (log v)·h_W
        res = linprog(-cvec, A_ub=A, b_ub=np.ones(len(W)), bounds=(0, None), method="highs"); nlp += 1
        g = [max(0, int(math.floor(x * (1 - 1e-9) * 2 ** U)) - 1) for x in res.x]
        for _ in range(60):                                   # 厳密な確かめ（整数）: Σ_{s|σ} ĝ(s) ≤ 1
            if all(sum(g[k] for k in d) <= 2 ** U for d in divs): break
            g = [x - (x >> 20) - 1 if x > 0 else 0 for x in g]
        else:
            raise SystemExit("許容にできない")
        val = sum(Fr(x, s) for x, s in zip(g, W)) / 2 ** U              # h_W の下界 Σ ĝ(s)/s（厳密）
        # ∫_{b0}^{b1} log v dv/v = (log²b1 − log²b0)/2 = log(b1/b0)·log(b0·b1)/2 の下界
        w = log_low(Fr(b1, b0), SH) * log_low(Fr(b0 * b1), SH) // 2    # 2^-2SH 単位
        if w > 0: mass += (val.numerator * w) // val.denominator
        if hW is not None: hW.append((b0, b1, float(val)))
    D = Fr(1)
    for p in P: D *= Fr(p - 1, p)
    mass_low = Fr(mass, 2 ** (2 * SH))
    cost_up = sum(iv.log(p) / (p - 1) for p in P).b
    gamma_up = iv.mpf("0.5772156649015329")                  # γ < 0.5772156649015329
    c_up = mp.mpf(gamma_up.b) + cost_up - mp.mpf(D.numerator) / D.denominator * (mp.mpf(mass_low.numerator) / mass_low.denominator) + mp.mpf(10) ** -20
    if verbose:
        dn = lambda x: mp.floor(x * 10 ** 6) / 10 ** 6            # 表示は安全な向きに丸める
        up = lambda x: mp.ceil(x * 10 ** 6) / 10 ** 6
        print(f"K={K} P={P} Vmax={Vmax}: LP {nlp} 個  D∫H ≥ {mp.nstr(dn(mp.mpf(D.numerator) * mass_low.numerator / (D.denominator * mass_low.denominator)), 8)}  費用 ≤ {mp.nstr(up(mp.mpf(cost_up)), 8)}  c ≤ {mp.nstr(up(c_up), 8)}  t={time.time() - t0:.0f}s", flush=True)
    return c_up

if __name__ == "__main__":
    K, Vmax = int(sys.argv[1]), int(sys.argv[2]); P = [int(v) for v in sys.argv[3].split(",")]
    main(K, Vmax, P)
