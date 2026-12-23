"""The 192 lattices at n = 3, H^2 = 13 outside Remark (ext) are the boundary kernel of
Sigma_{0,3} x S^1 with the marking of one boundary torus changed by a Dehn twist.

Kernel of the core: sum_j l_j = 0 and m_j = m_1.  Marking of torus j: l_j, m_j in the frame (e_j, f_j).
Twisted torus: l = e, m = f + nu e (nu is called c below).  Run:  python twisted_marking.py  (needs results/lagr_n3_B14.npy, sympy)."""
import itertools, pathlib
import numpy as np
from sympy import Matrix

def core(n, marks):
    rows = []
    r = np.zeros(2 * n, int)
    for j in range(n):
        r[j] += marks[j][0][0]; r[n + j] += marks[j][0][1]
    rows.append(r)
    for j in range(1, n):
        r = np.zeros(2 * n, int)
        r[j] += marks[j][1][0]; r[n + j] += marks[j][1][1]
        r[0] -= marks[0][1][0]; r[n] -= marks[0][1][1]
        rows.append(r)
    return np.array(rows)

H2 = lambda B: round(np.linalg.det(B @ B.T))
canon = lambda B: tuple(Matrix(B.tolist()).rref()[0])
I = np.eye(2, dtype=int); S = np.array([[0, 1], [-1, 0]])

for n in range(2, 7):
    for c in (1, 2, 3):
        g = np.array([[1, 0], [c, 1]])
        h = H2(core(n, [g] + [I] * (n - 1)))
        assert h == n * n + (n - 1) ** 2 * c * c
        print(f"n={n} c={c}: H^2={h} = n^2+(n-1)^2c^2")

A = np.load(pathlib.Path(__file__).resolve().parent.parent / "results" / "lagr_n3_B14.npy")
enum13 = {canon(B) for B in A if H2(B) == 13}
Sp = [np.linalg.matrix_power(S, k) for k in range(4)]
orb = set()
for pos in range(3):
    for c in (1, -1):
        g = np.array([[1, 0], [c, 1]])
        for ks in itertools.product(range(4), repeat=3):
            orb.add(canon(core(3, [(g @ Sp[ks[j]]) if j == pos else Sp[ks[j]] for j in range(3)])))
print("orbit of the twisted core:", len(orb), " inside the enumeration at H^2=13:", len(orb & enum13), "of", len(enum13))
assert len(orb) == 192 and orb <= enum13
