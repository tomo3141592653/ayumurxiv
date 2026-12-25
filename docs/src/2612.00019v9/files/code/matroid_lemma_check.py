"""補題の検算: 連結なマトロイド（階数 r、余階数 r*）の基の数は r r* + 1 以上。
小さい整数行列の列マトロイドを乱数で作り、連結なものについて確かめる。等号になる例の数も数える。
もう一つ: 列挙したラグランジアン（lagr_n*_B*.npy）について、非零の小行列式の数（＝基の数）と H^2 を比べる。"""
import itertools, random, sys
import numpy as np
from fractions import Fraction
def rank(cols):
    M = [list(map(Fraction, c)) for c in cols]
    if not M: return 0
    M = list(map(list, zip(*M))); r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
def bases(A):
    r = rank([A[:, j] for j in range(A.shape[1])]); m = A.shape[1]
    return r, [S for S in itertools.combinations(range(m), r) if rank([A[:, j] for j in S]) == r]
def components(m, B):
    # 連結成分: 基 B と B−e+f が両方基のとき e〜f、の同値類
    par = list(range(m))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    Bs = set(B)
    for S in B:
        for e in S:
            for f in range(m):
                if f not in S and tuple(sorted(set(S) - {e} | {f})) in Bs: par[find(e)] = find(f)
    return len({find(x) for x in range(m)})
random.seed(1); tested = eq = 0; worst = None
for trial in range(4000):
    r0 = random.randint(1, 4); m = random.randint(r0 + 1, 8)
    A = np.array([[random.choice([-1, 0, 0, 1, 1, 2]) for _ in range(m)] for _ in range(r0)])
    r, B = bases(A)
    if r == 0 or r == m: continue
    if components(m, B) != 1: continue
    tested += 1; need = r * (m - r) + 1
    assert len(B) >= need, (A, len(B), need)
    eq += len(B) == need
print(f"補題: 連結な {tested} 個で 基の数 ≥ r r*+1、等号 {eq} 個")
for f in sys.argv[1:]:
    Ls = np.load(f); n = Ls.shape[1]; from collections import Counter; c = Counter()
    for Bm in Ls:
        mins = [int(round(np.linalg.det(Bm[:, S].astype(float)))) for S in itertools.combinations(range(2 * n), n)]
        H2 = sum(x * x for x in mins); nb = sum(1 for x in mins if x); assert nb >= n * n
        c[(H2, nb, max(abs(x) for x in mins))] += 1
    print(f, "（H^2, 基の数, 小行列式の絶対値の最大）→ 個数:", dict(sorted(c.items())))
