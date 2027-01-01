"""ideal_census.py の重い部分（クランクシャフトの移動と KMT の三角形消去）を numba で書いたもの。"""
import math
import numpy as np
from numba import njit


@njit(cache=True)
def _rot(P, i, j, ang, idxs):
    # 頂点 idxs（弧）を P[i]→P[j] の軸の周りに ang 回す
    ax = P[j, 0] - P[i, 0]; ay = P[j, 1] - P[i, 1]; az = P[j, 2] - P[i, 2]
    L = math.sqrt(ax * ax + ay * ay + az * az); ax /= L; ay /= L; az /= L
    c = math.cos(ang); s = math.sin(ang)
    for q in idxs:
        vx = P[q, 0] - P[i, 0]; vy = P[q, 1] - P[i, 1]; vz = P[q, 2] - P[i, 2]
        d = vx * ax + vy * ay + vz * az
        cx = ay * vz - az * vy; cy = az * vx - ax * vz; cz = ax * vy - ay * vx
        P[q, 0] = P[i, 0] + vx * c + cx * s + ax * d * (1 - c)
        P[q, 1] = P[i, 1] + vy * c + cy * s + ay * d * (1 - c)
        P[q, 2] = P[i, 2] + vz * c + cz * s + az * d * (1 - c)


@njit(cache=True)
def mc(P, nmoves, seed):
    np.random.seed(seed)
    N = P.shape[0]
    for _ in range(nmoves):
        i = np.random.randint(N); j = np.random.randint(N)
        if i == j: continue
        if i > j: i, j = j, i
        ang = np.random.uniform(0, 2 * math.pi)
        if np.random.random() < 0.5:
            if j - i < 2: continue
            _rot(P, i, j, ang, np.arange(i + 1, j))
        else:
            if N - (j - i) < 2: continue
            idx = np.concatenate((np.arange(j + 1, N), np.arange(0, i)))
            _rot(P, i, j, ang, idx)


@njit(cache=True)
def _hit(P, n, a, b, c, skip0, skip1, skip2, skip3):
    e1x = P[b, 0] - P[a, 0]; e1y = P[b, 1] - P[a, 1]; e1z = P[b, 2] - P[a, 2]
    e2x = P[c, 0] - P[a, 0]; e2y = P[c, 1] - P[a, 1]; e2z = P[c, 2] - P[a, 2]
    for k in range(n):
        if k == skip0 or k == skip1 or k == skip2 or k == skip3: continue
        k2 = (k + 1) % n
        Ax = P[k, 0]; Ay = P[k, 1]; Az = P[k, 2]
        Dx = P[k2, 0] - Ax; Dy = P[k2, 1] - Ay; Dz = P[k2, 2] - Az
        hx = Dy * e2z - Dz * e2y; hy = Dz * e2x - Dx * e2z; hz = Dx * e2y - Dy * e2x
        det = hx * e1x + hy * e1y + hz * e1z
        if abs(det) < 1e-14: continue
        f = 1.0 / det
        sx = Ax - P[a, 0]; sy = Ay - P[a, 1]; sz = Az - P[a, 2]
        u = f * (sx * hx + sy * hy + sz * hz)
        if u <= 0 or u >= 1: continue
        qx = sy * e1z - sz * e1y; qy = sz * e1x - sx * e1z; qz = sx * e1y - sy * e1x
        v = f * (Dx * qx + Dy * qy + Dz * qz)
        if v <= 0 or u + v >= 1: continue
        t = f * (e2x * qx + e2y * qy + e2z * qz)
        if t > 0 and t < 1: return True
    return False


@njit(cache=True)
def kmt(P0):
    P = P0.copy(); n = P.shape[0]
    changed = True
    while changed and n > 3:
        changed = False
        i = 0
        while i < n and n > 3:
            a = (i - 1) % n; c = (i + 1) % n
            if not _hit(P, n, a, i, c, (i - 2) % n, a, i, c):
                for q in range(i, n - 1):
                    P[q, 0] = P[q + 1, 0]; P[q, 1] = P[q + 1, 1]; P[q, 2] = P[q + 1, 2]
                n -= 1; changed = True
            else:
                i += 1
    return P[:n].copy()
