"""分かれない原始ラグランジアンを「拡張族」（階数1の横断集合 P、小行列式は u を1つ含むものが ±1、v だけのものが ±m）かどうかで分ける。
拡張族なら H^2 = n^2 + m^2。それ以外の H^2 は Dinolt の定理2から 2n^2-3n+3 以上のはず。マトロイドの基の数も出す。
使い方: uv run python check_families.py lagr_n3_B14.npy 3
"""
import sys, itertools, numpy as np
from collections import Counter
F, n = sys.argv[1], int(sys.argv[2])
out = Counter()
for Bm in np.load(F):
    d = int(round(np.linalg.det((Bm @ Bm.T).astype(float))))
    mn = {c: int(round(np.linalg.det(Bm[:, list(c)].astype(float)))) for c in itertools.combinations(range(2*n), n)}
    nb = sum(1 for v in mn.values() if v)
    fam = None
    for pick in itertools.product(range(2), repeat=n):
        P = [j if p == 0 else n+j for j, p in enumerate(pick)]
        if np.linalg.matrix_rank(Bm[:, P].astype(float)) != 1: continue
        Q = [n+j if p == 0 else j for j, p in enumerate(pick)]
        others = [abs(v) for c, v in mn.items() if v and tuple(sorted(Q)) != c]
        if all(x == 1 for x in others) and len(others) == n*n:
            fam = abs(mn[tuple(sorted(Q))])
    out[(d, "拡張族 m=%s" % fam if fam is not None else "その他", nb)] += 1
for k, v in sorted(out.items(), key=lambda kv: (kv[0][0], kv[0][1])): print(f"H^2={k[0]} {k[1]} 基{k[2]}個: {v}")
