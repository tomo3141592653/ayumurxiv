"""n=2 の連結項の「SL2(Q) の和」の形を確かめる。
分かれない L ⇔ 写像 σ = B1^{-1} B2（det σ = -1）、g = σ ε（ε = diag(1,-1)）、k = |det B1|。
ガウス φ_y = exp(-π y |x|^2) の項は |det(iyC+D)|^{-c}。主張: |det(iyC+D)|^2 = k^2 y^2 (‖a^{-1} g' a‖_F^2 + 2)、a = diag(√y, 1/√y)、g' は g か その転置など。
y ≠ 1 で φ_y は SO(2) で不変でないので、K 不変なガウスだけでなく行列係数そのものの検算になる。
使い方: uv run python check_hecke_n2.py
"""
import numpy as np
A = np.load("lagr_n2_B13.npy")      # 行が基底、列 (e1,e2,f1,f2)
eps = np.diag([1.0, -1.0])
for y in [1.0, 1.7, 3.0]:
    a = np.diag([np.sqrt(y), 1/np.sqrt(y)]); ai = np.linalg.inv(a)
    bad = {"g": 0, "gT": 0, "ginv": 0, "eg": 0}
    for R in A.astype(float):
        C, D = R[:, :2], R[:, 2:]
        lhs = abs(np.linalg.det(1j*y*C + D))**2
        B1 = R[:, [0, 2]]; B2 = R[:, [1, 3]]       # トーラス1の (e1,f1)、トーラス2の (e2,f2)
        k = abs(np.linalg.det(B1)); s = np.linalg.inv(B1) @ B2
        for name, g in [("g", s @ eps), ("gT", (s @ eps).T), ("ginv", np.linalg.inv(s @ eps)), ("eg", eps @ s)]:
            rhs = k**2 * y**2 * ((ai @ g @ a)**2).sum() + 2*k**2*y**2
            # 正しい式なら rhs と lhs が一致
            if not np.isclose(lhs, k**2*y**2*(((ai @ g @ a)**2).sum()+2)): bad[name] += 1
    print(f"y={y}: 格子 {len(A)} 個、一致しなかった数", bad)
