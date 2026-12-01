"""定理 D の有限部分を、浮動小数の整数計画に頼らずに確かめる。
入力: n の一覧（v2_bounded.py が出した T(n) ≥ 1 の n）と K。各 n で、候補 C_n = {a : n/K < a ≤ n}。
(a) 双対の証明書: 線形緩和 max ∑ x_a/a（∑_{a|m} x_a ≤ 1、0 ≤ x）の双対 y_m ≥ 0（∑_{k} y_{ka} ≥ 1/a）を浮動小数で解き、
    有理数に丸めてから、すべての a で ∑_k y_{ka} ≥ 1/a を Fraction で確かめる（足りない a は y_a を足して直す）。
    ∑ y < 1 なら、その n では和が 1 以上の集合は無い（弱双対）。
(b) (a) で ∑ y ≥ 1 の n は、lcm の条件で枝を刈る深さ優先の全探索を Fraction で行い、和 > 1 の集合を全部列挙する。
    枝刈り: 残りの候補のうち、選んだ元と両立するものの逆数の和を足しても 1 以下なら打ち切る（上界は真の上界なので漏れない）。
使い方: python v2_certify.py K n1,n2,...   （または --from-log ファイル）
# no-test: 証明用の検算
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

K = int(sys.argv[1])
if sys.argv[2] == "--from-log":
    import re
    txt = open(sys.argv[3]).read()
    ns = [int(x) for x in re.search(r"BAD_NS: \[([0-9, ]*)\]", txt).group(1).split(",") if x.strip()]
else:
    ns = [int(x) for x in sys.argv[2].split(",")]


def certify_dual(n):
    cand = [a for a in range(1, n + 1) if K * a > n]
    ms = sorted({k * a for a in cand for k in range(1, n // a + 1)})
    mi = {m: j for j, m in enumerate(ms)}
    R, C, V = [], [], []
    for r_, a in enumerate(cand):
        for k in range(1, n // a + 1):
            R.append(r_); C.append(mi[k * a]); V.append(1.0)
    A = coo_matrix((V, (R, C)), shape=(len(cand), len(ms))).tocsr()
    res = linprog(np.ones(len(ms)), A_ub=-A, b_ub=-np.array([1.0 / a for a in cand]), bounds=[(0, None)] * len(ms), method="highs")
    SC = 10**12
    y = {m: Fr(math.ceil(v * SC), SC) if v > 0 else Fr(0) for m, v in zip(ms, res.x)}
    for a in cand:   # 正確に直す: 足りなければ y_a に足す
        s = sum(y[k * a] for k in range(1, n // a + 1))
        if s < Fr(1, a): y[a] += Fr(1, a) - s
    CERTS[n] = {str(m): str(v) for m, v in y.items() if v}
    return sum(y.values())


def enumerate_sets(n):
    cand = sorted((a for a in range(1, n + 1) if K * a > n))           # 小さい a（逆数が大きい）から
    inv = [Fr(1, a) for a in cand]
    out = []

    def ok(a, chosen):
        return all(a * b // math.gcd(a, b) > n for b in chosen)

    def dfs(i, chosen, s):
        if s > 1: out.append((list(chosen), s))
        # 上界: 残りで、選んだ元すべてと両立するものの逆数の和
        rest = [j for j in range(i, len(cand)) if ok(cand[j], chosen)]
        if s + sum(inv[j] for j in rest) <= 1: return
        for t, j in enumerate(rest):
            chosen.append(cand[j]); dfs(j + 1, chosen, s + inv[j]); chosen.pop()
    dfs(0, [], Fr(0))
    # dfs は和 > 1 の集合の、和 > 1 を保ったまま元を足したものも数えるので、そのまま全部返す
    return out


CERTS = {}
allsets = []
for n in ns:
    bound = certify_dual(n)
    if bound < 1:
        continue
    sets = enumerate_sets(n)
    print(f"  n={n}: 双対の上界 {float(bound):.6f} ≥ 1 → 全探索で和 > 1 の集合 {len(sets)} 個: {[(S, str(v)) for S, v in sets]}", flush=True)
    allsets += [(n, S, v) for S, v in sets]
import json
json.dump({"K": K, "certificates": CERTS}, open(f"v2_certs_K{K}.json", "w"))
print(f"K={K}: n {len(ns)} 個を確かめた。和 > 1 の集合: {[(n, S) for n, S, v in allsets]}", flush=True)
