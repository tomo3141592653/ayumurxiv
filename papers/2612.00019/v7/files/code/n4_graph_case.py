"""n = 4, the case where some pair of tori carries no relation (Section 6, proof for n = 4).
Then L is the graph {(x, Ax)} of an integral anti-symplectic A between two pairs of tori when
H^2 < 64, and H^2 >= 4 |A|_F^2. This script lists all integral A with A^t J A = -J and
|A|_F^2 <= T (default 6), and reports H^2 and whether the graph is indecomposable.
Expected: no indecomposable graph with |A|^2 <= 5; the first ones have |A|^2 = 6 and H^2 = 25.
"""
import itertools
import sys
from collections import Counter

import numpy as np

T = int(sys.argv[1]) if len(sys.argv) > 1 else 6
J = np.kron(np.eye(2, dtype=int), np.array([[0, 1], [-1, 0]]))
vals = [v for v in range(-2, 3) if v]


def rank(M):
    return np.linalg.matrix_rank(M.astype(float))


def indecomposable(R):
    """R: 4 x 8 basis in coordinates (e_a f_a e_b f_b | e_c f_c e_d f_d), tori a, b, c, d"""
    tori = [[0, 1], [2, 3], [4, 5], [6, 7]]
    for k in (1, 2):
        for A in itertools.combinations(range(4), k):
            if 0 not in A:
                continue
            ca = [c for t in A for c in tori[t]]
            cb = [c for c in range(8) if c not in ca]
            if (4 - rank(R[:, cb])) + (4 - rank(R[:, ca])) == 4:
                return False
    return True


cnt = Counter()
first = {}
for k in range(4, T + 1):
    for pos in itertools.combinations(range(16), k):
        for sg in itertools.product(vals, repeat=k):
            if sum(s * s for s in sg) > T:
                continue
            A = np.zeros(16, dtype=int)
            A[list(pos)] = sg
            A = A.reshape(4, 4)
            if not (A.T @ J @ A == -J).all():
                continue
            R = np.hstack([np.eye(4, dtype=int), A])
            h2 = int(round(np.linalg.det((R @ R.T).astype(float))))
            ind = indecomposable(R)
            key = (int((A * A).sum()), h2, ind)
            cnt[key] += 1
            first.setdefault(key, A)
for (nrm, h2, ind), c in sorted(cnt.items()):
    print(f"|A|^2={nrm} H^2={h2} {'indecomposable' if ind else 'split'}: {c}")
for key, A in sorted(first.items()):
    if key[2]:
        print("example", key, A.tolist())
        break
