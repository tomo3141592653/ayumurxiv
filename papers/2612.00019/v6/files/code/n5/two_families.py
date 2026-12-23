"""積の核でない分かれない格子の二つの族の高さ。
(a) 標準形 u_j=e_j, v_j=f_j, g=1, h=(2,1,...,1), b=0:  H = n+3
(b) (I B)、B = 完全二部グラフ K_{2,n-2} の隣接行列:      H = 2n-3
行は (e_1..e_n | f_1..f_n)。"""
import sys
import numpy as np
sys.path.insert(0, "..")
from product_kernel import is_product_kernel

def H2(R):
    n = R.shape[0]
    return round(abs(np.linalg.det(1j * R[:, :n] + R[:, n:])) ** 2)

def lagr(R):
    n = R.shape[0]; C, D = R[:, :n], R[:, n:]
    return not (C @ D.T - D @ C.T).any()

for n in range(3, 9):
    Ra = np.zeros((n, 2 * n), dtype=int)
    Ra[0, :n] = [2] + [1] * (n - 1)
    Ra[1, n] = 1; Ra[1, n + 1] = -2          # f_1 - 2 f_2
    for k in range(2, n):
        Ra[k, n + 1] = 1; Ra[k, n + k] = -1  # f_2 - f_k
    B = np.zeros((n, n), dtype=int); B[:2, 2:] = 1; B[2:, :2] = 1
    Rb = np.hstack([np.eye(n, dtype=int), B])
    print(n, "normal form h=(2,1..):", H2(Ra), (n + 3) ** 2, lagr(Ra), "product" if is_product_kernel(Ra) else "NOT product",
          "| K_{2,n-2}:", H2(Rb), (2 * n - 3) ** 2, lagr(Rb), "product" if is_product_kernel(Rb) else "NOT product")
