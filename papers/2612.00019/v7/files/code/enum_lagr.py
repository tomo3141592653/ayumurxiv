"""Z^{2n}（n 個のトーラスの H_1、交叉形式つき）の原始ラグランジアン L で、分かれないもの（indecomposable）を高さ H(L)^2 ≤ B まで全部数える。
H(L)^2 = L の基底のグラム行列式。次元 n ≤ 4 では逐次最小のベクトルが基底になり、∏λ_i^2 ≤ γ_n^n H^2（γ_3^3 = 2、γ_4^4 = 4）。
分かれない L はノルム 1 のベクトルを含まない（1つのトーラスに載るベクトルがあると分かれる）ので λ_i^2 ≥ 2。
使い方: python enum_lagr.py n B
"""
import sys, itertools
from fractions import Fraction
import numpy as np
n, B = int(sys.argv[1]), int(sys.argv[2])
gam = {2: Fraction(4, 3), 3: 2, 4: 4}[n]
PB = int(gam * B)                       # ∏λ_i^2 の上限
maxnorm = PB // 2 ** (n - 1)
def vecs(d, N):                         # ノルム^2 ≤ N の Z^d のベクトル
    out = [()]
    for _ in range(d):
        new = []
        for v in out:
            s = sum(x * x for x in v); r = int((N - s) ** 0.5)
            for x in range(-r, r + 1):
                if s + x * x <= N: new.append(v + (x,))
        out = new
    return out
V = np.array([v for v in vecs(2 * n, maxnorm) if any(v)], dtype=np.int64)
nr = (V * V).sum(1)
V = V[nr >= 2]; nr = nr[nr >= 2]
supp = np.array([sum(1 for j in range(n) if v[j] or v[n + j]) for v in V]); V = V[supp >= 2]; nr = nr[supp >= 2]   # 1つのトーラスに載るベクトルがあると分かれる
o = np.argsort(nr, kind="stable"); V = V[o]; nr = nr[o]
# 符号を除く: 最初の非零成分が正のものだけ（基底ベクトルの符号は L を変えない）
first = np.array([v[np.nonzero(v)[0][0]] for v in V]); V = V[first > 0]; nr = nr[first > 0]
J = np.zeros((2 * n, 2 * n), dtype=np.int64)
for j in range(n): J[j, n + j] = 1; J[n + j, j] = -1
W = V @ J                                # ω(v, w) = (vJ)·w
m = len(V); print(f"n={n} B={B} ベクトル {m} 本（ノルム^2 2..{maxnorm}）", flush=True)
def rref(M):
    M = [[Fraction(int(x)) for x in r] for r in M]; r = 0; piv = []
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return tuple(tuple(x) for x in M[:r])
def rank(M): return len(rref(M)) if len(M) else 0
def indecomposable(Bm):
    for k in range(1, n):
        for A in itertools.combinations(range(n), k):
            if 0 not in A: continue      # 補集合と対で1回
            ca = [j for j in A] + [n + j for j in A]; cb = [c for c in range(2 * n) if c not in ca]
            ra = n - rank(Bm[:, cb]); rb = n - rank(Bm[:, ca])
            if ra + rb == n: return False
    return True
def minors_gcd(Bm):
    g = 0
    for cols in itertools.combinations(range(2 * n), n):
        g = np.gcd(g, int(round(np.linalg.det(Bm[:, cols].astype(float)))))
        if g == 1: return 1
    return g
found = {}
def rec(idx, cand, prod):
    k = len(idx)
    if k == n:
        Bm = V[list(idx)]; G = Bm @ Bm.T; d = int(round(np.linalg.det(G.astype(float))))
        if d < 1 or d > B: return
        if minors_gcd(Bm) != 1: return
        key = rref(Bm)
        if key in found: return
        found[key] = (d, indecomposable(Bm), Bm.copy()); return
    for i in cand:
        p = prod * int(nr[i])
        if p * int(nr[i]) ** (n - k - 1) > PB: break   # 残りは nr[i] 以上
        nxt = cand[(cand > i) & (W[i] @ V[cand].T == 0)]
        rec(idx + (i,), nxt, p)
FIX = len(sys.argv) > 3            # 第3引数があれば: 最初のベクトルを e1+e2 に固定し、対称性（トーラスの入れ替えと各トーラスの90度回転）で広げる
if FIX:
    e12 = np.zeros(2 * n, dtype=np.int64); e12[0] = e12[1] = 1
    i0 = int(np.nonzero((V == e12).all(1))[0][0])
    allc = np.arange(m); rec((i0,), allc[(allc != i0) & (W[i0] @ V.T == 0)], 2)   # 残りは順序なし（i0 より前のノルム2も許す）
else:
    rec((), np.arange(m), 1)
if FIX:
    import itertools as it
    def act(Bm, perm, rots):
        out = np.zeros_like(Bm)
        for j in range(n):
            e, f = Bm[:, j], Bm[:, n + j]
            for _ in range(rots[j]): e, f = -f, e
            out[:, perm[j]] = e; out[:, n + perm[j]] = f
        return out
    base = list(found.values()); found = {}
    for d, ind, Bm in base:
        for perm in it.permutations(range(n)):
            for rots in it.product(range(2), repeat=n):      # 180度回転は L を変えない成分ごとの符号なので 0・90度だけ…ではない: 下で4通り回す
                pass
    for d, ind, Bm in base:
        for perm in it.permutations(range(n)):
            for rots in it.product(range(4), repeat=n):
                B2 = act(Bm, perm, rots); key = rref(B2)
                if key not in found: found[key] = (d, ind, B2)
from collections import Counter
cnt = Counter((d, ind) for d, ind, _ in found.values())
for (d, ind), c in sorted(cnt.items()): print(f"H^2={d} {'分かれない' if ind else '分かれる'}: {c} 個")
np.save(f"lagr_n{n}_B{B}.npy", np.array([b for d, ind, b in found.values() if ind]))
