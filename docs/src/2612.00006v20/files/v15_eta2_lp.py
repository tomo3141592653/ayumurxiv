"""#542 v15: find the profile q (y' = eps0 q) by linear programming on the rigorous cell matrix.

Not part of the proof: it only proposes q.  The proof (v15_eta2.py) checks the rounded q on every cell.
minimize  sum_{l<=L0} q_l r_l + q_tail * r_{L0+1}(1-e^{-2h})/(1-e^{-h})   (= sum_l q_l r_l)
s.t.      q >= 0, sum q = 1, and on every cell  M' q >= rhs,
where M' lowers the deep coefficients (= 1) by the margin MU.  Rows are added until every cell holds.
Output: v15_profile_lp.txt in the current folder, so that the attached v15_profile.txt is not
overwritten (integers k_l with q_l = k_l / 2^50 for l <= L0; q_tail = 1 - sum).

Run: python v15_eta2_lp.py [MU]   (after v15_eta2_build.py; SciPy with HiGHS; the profile of Theorem Z used MU = 0.05)
"""
import os
import sys
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
D = np.load("v15_cells.npz")
M, rhs, L0 = D["M"], D["rhs"], int(D["L0"])
MU = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
R1 = np.log(5e8)
h = 0.01
r = R1 * np.exp(h * np.arange(L0))
c = np.concatenate([r, [R1 * np.exp(h * L0) * (1 - np.exp(-2 * h)) / (1 - np.exp(-h))]])

Mp = M.copy()
Mp[:, :L0] = np.where(M[:, :L0] == 1.0, 1.0 - MU, M[:, :L0])
Mp[:, L0] = np.where(M[:, L0] > 0, M[:, L0] * (1 - MU), M[:, L0])
SC = 1.0  # rows are in units of eps0 already

n = len(rhs)
rows = np.arange(0, n, 8)
for it in range(8):
    res = linprog(c, A_ub=-Mp[rows], b_ub=-rhs[rows], A_eq=np.ones((1, L0 + 1)), b_eq=[1.0],
                  bounds=[(0, None)] * (L0 + 1), method="highs",
                  options={"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10})
    if res.status != 0:
        print("LP failed:", res.message)
        sys.exit(1)
    q = res.x
    # round down the free part to the grid 2^-50, tail takes the rest
    k = np.floor(np.maximum(q[:L0], 0) * 2.0**50).astype(np.int64)
    qt = Fraction(1) - Fraction(int(k.sum()), 2**50)
    qq = np.concatenate([k / 2.0**50, [float(qt)]])
    sl = M @ qq - rhs
    bad = np.nonzero(sl <= 1e-13)[0]
    print(f"iter {it}: rows {len(rows)}, mean r' = {res.fun:.6f}, q_1 = {q[0]:.5f}, q_tail = {float(qt):.3e},"
          f" min slack {sl.min():.3e} at t-cell {sl.argmin()}, bad cells {len(bad)}", flush=True)
    if len(bad) == 0:
        break
    rows = np.union1d(rows, bad)
with open("v15_profile_lp.txt", "w") as f:
    f.write(f"# q_l = k_l / 2^50 for l = 1..{L0}; q_tail = 1 - sum (levels > {L0}: eps0 Z'_l = eps0 q_tail e^(-2(l-{L0})h))\n")
    f.write(f"# LP margin MU = {MU}; mean r' (float) = {res.fun:.9f}\n")
    for i, kk in enumerate(k):
        f.write(f"{i+1} {kk}\n")
print("wrote v15_profile_lp.txt")
