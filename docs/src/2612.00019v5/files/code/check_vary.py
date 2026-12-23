"""Lemma (variance at height y) の検算: n=2 の分かれない原始ラグランジアンで
H_y^2 = y^4 detC^2 + y^2 m + detD^2 を小行列式から出し、
(1) det C != 0 なら混合の小行列式が2つ以上非零
(2) det C == 0 なら H_y^2 = g^2 (α^2+β^2)^2 y^2 + d^2 の形で、(α,β)=(1,±1) 以外は α^2+β^2 >= 5
を列挙した全部で確かめる。使い方: python check_vary.py lagr_n2_B13.npy"""
import sys, itertools, numpy as np
from math import gcd
A = np.load(sys.argv[1], allow_pickle=True)
n = 2
def minors(M):
    return {B: round(np.linalg.det(M[:, list(B)])) for B in itertools.combinations(range(4), 2)}
def split(M):
    # 列 (e1,e2,f1,f2)。トーラス1 = 列 0,2、トーラス2 = 列 1,3。分かれる ⇔ 階数が足して 2
    r1 = np.linalg.matrix_rank(M[:, [0, 2]]); r2 = np.linalg.matrix_rank(M[:, [1, 3]])
    return r1 + r2 == 2
cnt = dict(total=0, detC=0, fam=0, other0=0); bad = 0
for M in A:
    M = np.array(M).reshape(2, 4)
    if split(M): continue
    cnt['total'] += 1
    mn = minors(M); c = mn[(0, 1)]; d = mn[(2, 3)]
    mixed = [mn[B] for B in [(0, 2), (0, 3), (1, 2), (1, 3)]]
    m = sum(x * x for x in mixed)
    if c != 0:
        cnt['detC'] += 1
        if sum(1 for x in mixed if x) < 2: bad += 1
    else:
        s = round(m ** 0.5)
        if s * s != m: bad += 1; continue
        # m = g^2 (α^2+β^2)^2
        ok = False
        for g in range(1, s + 1):
            if s % g == 0 and gcd(g, abs(d)) == 1:
                q = s // g
                if q == 2: ok = True; cnt['fam'] += 1; break
                if q >= 5: ok = True; cnt['other0'] += 1; break
        if not ok: bad += 1
print(cnt, 'bad', bad)
