"""太さゼロの等辺ランダム多角形（理想鎖）で結び目の型を数える。
目的: Xiong ほか 2021 が Alexander の3値だけでは見分けられず表に載せなかった 8_20 の理想鎖の出やすさを、
3色の塗り分けの数（8_20 は H1(二重分岐被覆)=Z9 で塗り方9通り、3_1#3_1 は Z3+Z3 で27通り）で分けて出す。
同じ計算で 7_1・8_1・8_19 も数え、Xiong の値と照らして方法を確かめる。

多角形: 正多角形から始めて、ランダムな2頂点を軸に間の弧を回すクランクシャフトの移動（等辺・閉を保つ）を重ね、
N 回ごとに1つ取る。結び目の判定: KMT の三角形消去で頂点を減らし、射影の Alexander 行列の小行列式を
t = −1, e^{2πi/3}, i, e^{2πi/5}, e^{4πi/5}, e^{2πi/7} で数値で評価（|Δ(t)|）、3色の塗り分けの空間の次元（GF(3) の階数）。
使い方: uv run --no-project --with numpy python ideal_census.py N samples seed out.jsonl
"""
import sys, json, math, time
import numpy as np

TS = np.exp(2j * np.pi * np.array([1 / 2, 1 / 3, 1 / 4, 1 / 5, 2 / 5, 1 / 7]))


def regular(N):
    th = 2 * np.pi * np.arange(N) / N
    R = 0.5 / math.sin(math.pi / N)
    return np.stack([R * np.cos(th), R * np.sin(th), np.zeros(N)], 1)


def rotate(P, i, j, ang):
    """頂点 i と j（i<j）を結ぶ軸の周りに、間の頂点 i+1..j-1 を ang 回す。"""
    a = P[i]; k = P[j] - a; k = k / np.linalg.norm(k)
    V = P[i + 1:j] - a
    c, s = math.cos(ang), math.sin(ang)
    P[i + 1:j] = a + V * c + np.cross(k, V) * s + np.outer(V @ k, k) * (1 - c)


def mc(P, nmoves, rng):
    N = len(P)
    for _ in range(nmoves):
        i, j = sorted(rng.choice(N, 2, replace=False))
        if j - i < 2:
            continue
        if rng.random() < 0.5:
            rotate(P, i, j, rng.uniform(0, 2 * np.pi))
        else:  # 外側の弧を回す: 頂点を巡回させて同じ操作
            P[:] = np.roll(P, -j, 0)
            rotate(P, 0, N - j + i, rng.uniform(0, 2 * np.pi))
            P[:] = np.roll(P, j, 0)


def seg_tri_hit(A, B, p0, p1, p2):
    """線分群 A→B が三角形 p0p1p2 を貫くか（Möller–Trumbore、端点ちょうどは無視できる確率0）。"""
    e1 = p1 - p0; e2 = p2 - p0
    D = B - A
    h = np.cross(D, e2); a = h @ e1
    ok = np.abs(a) > 1e-14
    f = np.where(ok, 1 / np.where(ok, a, 1), 0)
    s = A - p0
    u = f * np.einsum('ij,ij->i', s, h)
    q = np.cross(s, e1)
    v = f * np.einsum('ij,ij->i', D, q)
    t = f * (q @ e2)
    return np.any(ok & (u > 0) & (v > 0) & (u + v < 1) & (t > 0) & (t < 1))


def kmt(P):
    """三角形消去: 頂点 i を、三角形 (i-1, i, i+1) を他の辺が貫かないなら除く。変化が無くなるまで。"""
    P = P.copy()
    changed = True
    while changed and len(P) > 3:
        changed = False
        i = 0
        while i < len(P) and len(P) > 3:
            n = len(P)
            a, b, c = P[(i - 1) % n], P[i], P[(i + 1) % n]
            idx = np.arange(n)
            # 三角形に接する辺 (i-2,i-1),(i-1,i),(i,i+1),(i+1,i+2) を除いた辺
            ex = {(i - 2) % n, (i - 1) % n, i, (i + 1) % n}
            m = np.array([k not in ex for k in idx])
            A = P[idx[m]]; B = P[(idx[m] + 1) % n]
            if not seg_tri_hit(A, B, a, b, c):
                P = np.delete(P, i, 0); changed = True
            else:
                i += 1
    return P


def crossings(P, rng):
    """ランダムな向きに射影して交差（下の辺 i, パラメタ u, 上の辺 j, v, 符号）を返す。"""
    n = len(P)
    d = rng.normal(size=3); d /= np.linalg.norm(d)
    e1 = np.cross(d, rng.normal(size=3)); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
    Q = np.stack([P @ e1, P @ e2], 1); h = P @ d
    out = []
    for i in range(n):
        a, b = Q[i], Q[(i + 1) % n]
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            c, e = Q[j], Q[(j + 1) % n]
            r, s_ = b - a, e - c
            den = r[0] * s_[1] - r[1] * s_[0]
            if abs(den) < 1e-15:
                continue
            u = ((c - a)[0] * s_[1] - (c - a)[1] * s_[0]) / den
            v = ((c - a)[0] * r[1] - (c - a)[1] * r[0]) / den
            if not (0 < u < 1 and 0 < v < 1):
                continue
            hi = h[i] + u * (h[(i + 1) % n] - h[i]); hj = h[j] + v * (h[(j + 1) % n] - h[j])
            if hi < hj:
                out.append((i, u, j, v, 1 if den > 0 else -1))
            else:
                out.append((j, v, i, u, 1 if den < 0 else -1))
    return out


def invariants(P, rng):
    X = crossings(P, rng)
    m = len(X)
    if m == 0:
        return [1.0] * len(TS), 1, 0, None
    unders = sorted([(i + u, k) for k, (i, u, j, v, s) in enumerate(X)])
    pos = {k: q for q, (_, k) in enumerate(unders)}
    up = np.array([p for p, _ in unders])
    over_arc = [(np.searchsorted(up, j + v) - 1) % m for (i, u, j, v, s) in X]
    vals = []
    for t in TS:
        M = np.zeros((m, m), complex)
        for k, (i, u, j, v, s) in enumerate(X):
            q = pos[k]; ain = (q - 1) % m; aout = q; ao = over_arc[k]
            M[k, ao] += 1 - t
            if s > 0: M[k, ain] += t; M[k, aout] += -1
            else: M[k, ain] += -1; M[k, aout] += t
        vals.append(abs(np.linalg.det(M[1:, 1:])) if m > 1 else 1.0)
    # 3色の塗り分け: 各交差で 2*over - in - out = 0 (mod 3)。解空間の次元
    C = np.zeros((m, m), int)
    for k, (i, u, j, v, s) in enumerate(X):
        q = pos[k]; C[k, over_arc[k]] += 2; C[k, (q - 1) % m] -= 1; C[k, q] -= 1
    nul = m - rank_mod(C % 3, 3)
    c32 = None
    if (abs(vals[0] - 9) < 0.01 or abs(vals[0] - 15) < 0.01) and nul == 2:  # 8_20 の欄と 8_21 の欄（1/1 17:00 に 15 を足した）
        c32 = cover3_rank2(X, pos, over_arc, m)
    return vals, nul, m, c32


def cover3_rank2(X, pos, over_arc, m):
    # 8_20 と 10_140 などを分ける: 3重分岐被覆の H1 の 2-階数（8_20 は Z4+Z4 で2、10_140 は Z2^4 で4）。
    # Alexander 行列の t を t^2+t+1 の同伴行列 T に置き換えたものが H1(Σ3) を表示する。
    T = np.array([[0, -1], [1, -1]]); I2 = np.eye(2, dtype=int)
    B = np.zeros((2 * m, 2 * m), int)
    for k, (i, u, j, v, s) in enumerate(X):
        q = pos[k]; ain = (q - 1) % m; aout = q; ao = over_arc[k]
        blk = lambda a, M: B.__setitem__((slice(2 * k, 2 * k + 2), slice(2 * a, 2 * a + 2)), B[2 * k:2 * k + 2, 2 * a:2 * a + 2] + M)
        blk(ao, I2 - T)
        if s > 0: blk(ain, T); blk(aout, -I2)
        else: blk(ain, -I2); blk(aout, T)
    Bm = B[2:, 2:] % 2
    return Bm.shape[0] - rank_mod(Bm, 2)


def rank_mod(A, p):
    A = A.copy() % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i, c]), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        for i in range(rows):
            if i != r and A[i, c]: A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows: break
    return r


if __name__ == '__main__':
    N, S, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = np.random.default_rng(seed)
    import ic_fast as F
    P = regular(N)
    F.mc(P, 20 * N, seed)
    t0 = time.time()
    with open(out, 'a') as f:
        for s in range(S):
            F.mc(P, N, int(rng.integers(2**31)))
            R = F.kmt(P)
            vals, nul, m, c32 = invariants(R, rng)
            rec = {'N': N, 'v': [round(x, 3) for x in vals], 'c3': nul, 'nv': len(R), 'nx': m}
            if c32 is not None: rec['c32'] = c32
            f.write(json.dumps(rec) + '\n')
            if s % 200 == 0:
                f.flush(); print(s, len(R), m, round(time.time() - t0, 1), flush=True)
