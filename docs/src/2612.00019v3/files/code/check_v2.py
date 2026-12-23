"""Numerical checks for Sections 6 and 7 (version 2). Needs numpy.
1. The example of Corollary 13: primitive, isotropic, H^2 = 32.
2. H_y(L_{u,s})^2 = (k x + n - k)^2 x^(n-k-1) with k frames (e_j, f_j), x = y^2.
3. Rank-one formula H_y^2 = x g^2 |h|^4 + (b.h)^2 on random data (distance by Gram determinants).
"""
import itertools
import math
import numpy as np

# coordinates (e1, f1, e2, f2, e3, f3)
M = np.array([[1, -1, 1, 0, 1, 0], [1, 1, 0, -2, 0, 0], [0, 0, 0, 1, 0, -1]])
J = np.kron(np.eye(3, dtype=int), np.array([[0, 1], [-1, 0]]))
minors = [round(np.linalg.det(M[:, list(c)])) for c in itertools.combinations(range(6), 3)]
assert not (M @ J @ M.T).any(), "not isotropic"
assert math.gcd(*minors) == 1, "not primitive"
assert round(np.linalg.det(M @ M.T)) == 32
print("example: isotropic, primitive, H^2 = 32")


def hy2(rows, x, n):
    """rows in coordinates (e_1..e_n | f_1..f_n)"""
    R = np.array(rows, float)
    C, D = R[:, :n], R[:, n:]
    return np.linalg.det(x * C @ C.T + D @ D.T)


for n in (2, 3, 4, 5):
    for k in range(n + 1):
        for x in (1.3, 2.0, 5.5):
            w = [0] * (2 * n)
            for j in range(n):
                w[j if j < k else n + j] = 1
            rows = [w]
            for j in range(1, n):
                r = [0] * (2 * n)
                for t, sg in ((0, 1), (j, -1)):
                    if t < k:
                        r[n + t] = sg
                    else:
                        r[t] = -sg
                rows.append(r)
            want = (k * x + n - k) ** 2 * x ** (n - k - 1)
            assert abs(hy2(rows, x, n) - want) < 1e-8 * want
print("H_y(L_{u,s})^2 = (kx+n-k)^2 x^(n-k-1): ok for n <= 5")

rng = np.random.default_rng(1)
for _ in range(200):
    n = int(rng.integers(2, 6))
    h = rng.integers(-3, 4, n)
    if math.gcd(*[int(v) for v in h]) != 1 or not h.all():
        continue
    g = int(rng.integers(1, 4))
    b = rng.integers(-3, 4, n)
    x = float(rng.uniform(1.1, 4))
    # a Q-basis of h-perp in the f-coordinates: h_0 f_j - h_j f_0. The ratio of Gram
    # determinants is the squared distance of w = (y g h | b) from the span of L_F; the
    # covolume of the lattice h-perp is |h| (standard for primitive h).
    B = np.zeros((n - 1, 2 * n))
    for j in range(1, n):
        B[j - 1, n] = -h[j]
        B[j - 1, n + j] = h[0]
    w = np.concatenate([math.sqrt(x) * g * h, b]).astype(float)
    W = np.vstack([w, B])
    dist2 = np.linalg.det(W @ W.T) / np.linalg.det(B @ B.T)
    hh = float(h @ h)
    want = x * g * g * hh * hh + float(b @ h) ** 2
    assert abs(hh * dist2 - want) < 1e-8 * want
print("rank-one formula: ok")
