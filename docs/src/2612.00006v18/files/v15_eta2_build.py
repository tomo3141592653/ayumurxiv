"""#542 v15: the matrix of rigorous cell coefficients (rows: cells of t in [r_1, T1]; columns: the
free levels 1..L0 and the tail column), saved to v15_cells.npz in the current folder (85 MB).  Used by v15_eta2_lp.py (to find
the profile) and by v15_eta2.py (to verify it).

Run: python v15_eta2_build.py   (about 8 minutes, under 1 GB of memory)
"""
import os
import sys
import time
import numpy as np
from mpmath import mpf, exp as mexp, log as mlog

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v15_eta2_cells as C

L0 = 400            # free levels 1..L0; levels > L0 follow the tail eps0 Z'_l = g e^{-2(l-L0)h}
LMAX = 1100         # r_1100 > 1.1e6 > T1 e^h: every level beyond is deep on every cell
T1 = 1e5
REL = 1e-4          # relative width of the cells
EPS0_LO = 0.000108893450058169



def tail_shape():
    """shape_l = (eps0 Z'_{l-1} - eps0 Z'_l)/g = e^{-2(l-1-L0)h}(1 - e^{-2h}) for L0 < l <= LMAX,
    and the mass beyond LMAX, e^{-2(LMAX-L0)h} (outward float intervals)"""
    h = mpf(1) / 100
    sh = np.array([C.iv_const(mexp(-2 * (l - 1 - L0) * h) * (1 - mexp(-2 * h)))
                   for l in range(L0 + 1, LMAX + 1)])
    rest = C.iv_const(mexp(-2 * (LMAX - L0) * h))
    return sh, rest


def cells():
    r1 = C.dn(float(C.R1M), 2)          # a float below r_1 = log(5e8)
    edges = [r1]
    while edges[-1] < T1:
        edges.append(edges[-1] * (1 + REL))
    return np.array(edges)


def main():
    C.logfact_table(4000)
    lev = C.level_data(LMAX)
    sh, rest = tail_shape()
    E = cells()
    n = len(E) - 1
    M = np.empty((n, L0 + 1))
    rhs = np.empty(n)
    t0 = time.time()
    for i in range(n):
        ta, tb = E[i], E[i + 1]
        coef, deep = C.cell_coefs(ta, tb, lev, EPS0_LO, LMAX)
        M[i, :L0] = coef[:L0]
        ct = coef[L0:]
        prod = np.where(ct >= 0, sh[:, 0] * ct, sh[:, 1] * ct)       # lower bounds of shape*coef
        prod = C.dn(prod, 1)
        tot = np.sum(prod)
        tot = tot - 4 * len(prod) * 2.0**-52 * np.sum(np.abs(prod)) - 1e-300
        M[i, L0] = C.dn(tot + rest[0], 1)
        rhs[i] = C.up(26431 * C.up(np.exp(-ta), 3) / EPS0_LO, 2)
        if i % 5000 == 0:
            print(f"cell {i}/{n}  t={ta:.3f}  {time.time()-t0:.0f}s", flush=True)
    np.savez_compressed("v15_cells.npz", M=M, rhs=rhs, edges=E, L0=L0, LMAX=LMAX)
    print("saved", M.shape, f"{time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
