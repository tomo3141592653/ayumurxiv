"""有限の n で、基礎の重み（法 210 の連鎖、Phal の規則）を固定し、一部の m の重みだけを自由にした被覆の線形計画を解く。
目的は Σ_{2≤m≤n} ω(m) の最小化、条件はすべての a ∈ {2..n} の被覆 Σ_{u≤n/a} ω(au) ≥ 1/a。
自由にする族（どれも m の素因数の形で決まる）:
  one   : 最大素因数 P1(m) > √n（定理4の族。p のブロック）
  two   : one ＋ P1 ≤ √n かつ P1·P2² > n（二段のブロック。pq の倍数で閉じる）
  E<θ>_<K>  : one ＋ r_θ(m) ≥ n/K（r_θ = n^θ より大きい素因数の積、重複なし）
  all   : 全部（L_*(n)）
複数を + でつなぐと和集合（例 one+two+E0.25_16）。
出力: 基礎の総和 T0、線形計画の値 V、(1−V)·log n と (T0−V)·log n、自由な変数と効く行の数。
数値の診断で、証明ではない（浮動小数の HiGHS）。
使い方: python lp_families.py n 族 [族 ...]
# no-test: 探索用
"""
import sys
import math
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

HERE = __file__.rsplit("/", 1)[0]
DW = 3 << 20


def base_weights(n):
    z = np.load(f"{HERE}/v8_base_int64_100000.npz")
    M = z["m"]
    assert 2 * n < M.shape[1]
    ms = np.arange(n + 1)
    beta = np.full(n + 1, 4)
    for i, p in reversed(list(enumerate([2, 3, 5, 7]))):
        beta[ms % p == 0] = i
    w = np.zeros(n + 1)
    b = (2 * n) // np.maximum(ms, 1)
    for m in range(2, n + 1):
        w[m] = M[beta[m], b[m]] / DW / m
    return w


def factor_info(n):
    spf = np.zeros(n + 1, dtype=np.int64)
    for p in range(2, n + 1):
        if spf[p] == 0:
            sl = spf[p::p]
            sl[sl == 0] = p
    P1 = np.zeros(n + 1, dtype=np.int64)
    P2 = np.zeros(n + 1, dtype=np.int64)
    primes = [[] for _ in range(n + 1)]
    for m in range(2, n + 1):
        x = m
        ps = []
        while x > 1:
            p = spf[x]
            ps.append(int(p))
            while x % p == 0:
                x //= p
        ps.sort(reverse=True)
        primes[m] = ps
        P1[m] = ps[0]
        P2[m] = ps[1] if len(ps) > 1 else 0
    return P1, P2, primes


def family_mask(name, n, P1, P2, primes):
    mask = np.zeros(n + 1, bool)
    for part in name.split("+"):
        if part == "all":
            mask[2:] = True
        elif part == "one":
            mask |= P1 * P1 > n
        elif part == "two":
            mask |= (P1 * P1 <= n) & (P2 > 0) & (P1 * P2 * P2 > n)
        elif part.startswith("E"):
            th, K = part[1:].split("_")
            th = float(th); K = float(K)
            lo = n ** th
            for m in range(2, n + 1):
                r = 1
                for p in primes[m]:
                    if p > lo:
                        r *= p
                if r > 1 and r * K >= n:
                    mask[m] = True
        else:
            raise SystemExit(f"知らない族: {part}")
    mask[:2] = False
    return mask


def solve(n, w, free):
    L = math.log(n)
    idx = -np.ones(n + 1, dtype=np.int64)
    fv = np.nonzero(free)[0]
    idx[fv] = np.arange(len(fv))
    rows, cols, rhs = [], [], []
    r = 0
    for a in range(2, n + 1):
        mult = np.arange(a, n + 1, a)
        fm = mult[free[mult]]
        if len(fm) == 0:
            continue
        need = 1.0 / a - w[mult[~free[mult]]].sum()
        if need <= 0:
            continue  # 固定の部分だけで足りている行（自由な重みは ≥ 0）
        rows.extend([r] * len(fm)); cols.extend(idx[fm]); rhs.append(need)
        r += 1
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(r, len(fv)))
    res = linprog(np.ones(len(fv)), A_ub=-A, b_ub=-np.array(rhs), bounds=(0, None), method="highs")
    assert res.status == 0, res.message
    V = w[2:].sum() - w[fv].sum() + res.fun
    return V, len(fv), r, res


def main():
    n = int(sys.argv[1])
    L = math.log(n)
    w = base_weights(n)
    P1, P2, primes = factor_info(n)
    T0 = w[2:].sum()
    print(f"n={n} T0={T0:.6f} (1-T0)L={(1 - T0) * L:+.4f}", flush=True)
    for fam in sys.argv[2:]:
        free = family_mask(fam, n, P1, P2, primes)
        V, nv, nr, _ = solve(n, w, free)
        print(f"  {fam:24s} vars={nv:7d} rows={nr:6d} V={V:.6f} (1-V)L={(1 - V) * L:.4f} (T0-V)L={(T0 - V) * L:.4f}", flush=True)


if __name__ == "__main__":
    main()
