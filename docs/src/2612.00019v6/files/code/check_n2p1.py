"""H^2 = n^2+1 の分かれない原始ラグランジアンが、定理の形（階数1の横断集合 P と b·s=±1）になっているかを、enum_lagr.py の列挙結果で確かめる。
使い方: uv run python check_n2p1.py lagr_n3_B12.npy 3
"""
import sys, itertools, numpy as np
from collections import Counter
F, n = sys.argv[1], int(sys.argv[2])
A = np.load(F)
def minors(Bm):
    return {c: int(round(np.linalg.det(Bm[:, c].astype(float)))) for c in itertools.combinations(range(2*n), n)}
out = Counter()
for Bm in A:
    G = Bm @ Bm.T; d = int(round(np.linalg.det(G.astype(float))))
    if d != n*n+1: continue
    mn = minors(Bm); nz = {c: v for c, v in mn.items() if v}
    ok_unit = all(abs(v) == 1 for v in nz.values())
    # 横断集合で階数1のもの
    trans = []
    for pick in itertools.product(range(2), repeat=n):
        cols = [j if p == 0 else n+j for j, p in enumerate(pick)]
        if np.linalg.matrix_rank(Bm[:, cols].astype(float)) == 1: trans.append(pick)
    out[(len(nz), ok_unit, len(trans))] += 1
print(F, "H^2=n^2+1 の格子:", dict(out), "（基の数, 小行列式が全部±1, 階数1の横断集合の数）")
