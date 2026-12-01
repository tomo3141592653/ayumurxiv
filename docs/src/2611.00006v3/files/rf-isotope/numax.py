"""電波でコンパスが狂う周波数の上限 ν_max（ラジカル1個のスピン準位の最高と最低の差）を、同位体で置き換えたときに計算する。
出どころ: Leberecht ほか 2023 PNAS（PMC10334787）。ν_max は FAD•− 15核で 116 MHz、TrpH•+ 12核で 106 MHz、FAD 7核で 99.4 MHz、Trp 4核で 83.5 MHz。
テンソルは同論文の補足資料 表S1・S2（MHz、フラビンの主軸系）。src/leberecht2023_si.txt。
ハミルトニアン（MHz 単位、h=1）: H = ν_e (n·S) + Σ_k S·A_k·I_k、ν_e = 28.025 MHz/mT × 0.05 mT = 1.401 MHz。
行列は作らず、状態を (2, d1, d2, ...) のテンソルとして演算子を軸ごとに掛ける。最大・最小の固有値は scipy の eigsh（LinearOperator）。
同位体: 1H→2H は結合 × 0.15350（γD/γH）・I=1、14N→15N は × (−1.40275)（γ15N/γ14N）・I=1/2。
等価な等方核の組（メチル基3核、H1'/H1''）は、合成スピンの最大の組だけに絞れる（--exact で全空間と比べて確かめる）。"""
import sys, itertools, numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

def spin_ops(I):
    m = np.arange(I, -I - 1, -1)
    d = len(m)
    Iz = np.diag(m).astype(complex)
    Ip = np.zeros((d, d), complex)
    for i in range(1, d):
        Ip[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    Ix = (Ip + Ip.conj().T) / 2
    Iy = (Ip - Ip.conj().T) / 2j
    return [Ix, Iy, Iz]

def T(x):
    return np.array(x, float).reshape(3, 3)

# 表S1（FAD•−）: (名前, テンソル, 個数)
FAD = [
    ("N5",  T([-2.79, -0.08, 0, -0.08, -2.45, 0, 0, 0, 49.24]), 1, "N"),
    ("N10", T([-0.42, -0.06, 0, -0.06, -0.66, 0, 0, 0, 16.94]), 1, "N"),
    ("H8",  np.eye(3) * 12.33, 3, "H"),
    ("H1'", np.eye(3) * 11.41, 1, "H"),
    ("H1''", np.eye(3) * 11.41, 1, "H"),
    ("H6",  T([-5.63, 0.92, 0, 0.92, -14.77, 0, 0, 0, -12.15]), 1, "H"),
    ("H7",  np.eye(3) * -3.97, 3, "H"),
    ("H9",  T([1.88, -0.71, 0, -0.71, 3.01, 0, 0, 0, -0.14]), 1, "H"),
    ("N3",  T([-1.21, 0, 0, 0, -0.92, 0, 0, 0, -1.09]), 1, "N"),
    ("H3",  T([-0.84, -0.07, 0, -0.07, 1.06, 0, 0, 0, -1.81]), 1, "H"),
    ("N1",  T([-0.72, 0.08, 0, 0.08, -0.64, 0, 0, 0, 1.07]), 1, "N"),
]
# 表S2（TrpH•+）
TRP = [
    ("NE1", T([-1.48, 1.64, -1.29, 1.64, 15.82, -15.83, -1.29, -15.83, 12.70]), 1, "N"),
    ("HE1", T([-28.05, 5.78, 5.42, 5.78, -12.38, 8.61, 5.42, 8.61, -9.88]), 1, "H"),
    ("HB1", T([44.07, 0.44, 1.33, 0.44, 42.47, 1.77, 1.33, 1.77, 48.36]), 1, "H"),
    ("HE3", T([-16.01, 4.51, 5.49, 4.51, -13.58, 2.34, 5.49, 2.34, -11.44]), 1, "H"),
    ("HZ2", T([-12.40, 3.56, 4.17, 3.56, -9.93, 2.67, 4.17, 2.67, -8.25]), 1, "H"),
    ("HD1", T([-7.72, -4.40, -4.89, -4.40, -7.66, 2.59, -4.89, 2.59, -8.00]), 1, "H"),
    ("HH2", T([-1.21, -2.08, -1.91, -2.08, -7.81, -0.91, -1.91, -0.91, -8.49]), 1, "H"),
    ("N",   T([3.84, 0.66, -0.17, 0.66, 4.92, -0.34, -0.17, -0.34, 3.56]), 1, "N"),
    ("HA",  T([-1.50, -0.02, -0.19, -0.02, -1.03, 1.31, -0.19, 1.31, -5.29]), 1, "H"),
    ("HB2", T([4.42, -0.22, 1.08, -0.22, -0.47, 0.38, 1.08, 0.38, -0.11]), 1, "H"),
    ("HZ3", T([0.29, -1.79, -1.84, -1.79, -1.83, 1.04, -1.84, 1.04, -1.83]), 1, "H"),
    ("HN",  T([0.51, 1.54, -0.62, 1.54, 0.76, -0.67, -0.62, -0.67, -0.73]), 1, "H"),
]
GD = 0.15350          # γ(2H)/γ(1H)
GN15 = -1.40275       # γ(15N)/γ(14N)
NU_E = 28.025 * 0.05  # MHz、50 μT の電子のラーモア周波数

def build(radical, deut=(), n15=(), exact=False, keep=None):
    """核ごとに (I, A) の並びを作る。deut/n15 は置き換える核の名前（'all' で全部）。keep は名前の部分集合（論文の7核・4核の検算用）。
    等価な等方核の組は exact=False なら合成スピン最大の1本の組（I_tot = n·I）にまとめる。"""
    out = []
    for name, A, n, el in radical:
        if keep is not None and name not in keep:
            continue
        if el == "H":
            d = deut == "all" or name in deut
            I, f = (1.0, GD) if d else (0.5, 1.0)
        else:
            m = n15 == "all" or name in n15
            I, f = (0.5, GN15) if m else (1.0, 1.0)
        A = A * f
        if n > 1 and not exact:
            out.append((n * I, A))       # 合成スピン最大の組（等方・同一テンソルなので S·A·ΣI_k）
        else:
            out += [(I, A)] * n
    return out

def numax(nuclei, ndir=26, seed=0):
    """疎行列を一度組み立て、向きごとにゼーマン項だけ足して最大・最小の固有値を出す"""
    import scipy.sparse as sp
    dims = [2] + [int(round(2 * I + 1)) for I, _ in nuclei]
    N = int(np.prod(dims))
    S = spin_ops(0.5)
    def embed(ops):  # ops: {軸: 行列}
        M = sp.identity(1, dtype=complex, format="csr")
        for ax, d in enumerate(dims):
            M = sp.kron(M, sp.csr_matrix(ops[ax]) if ax in ops else sp.identity(d, dtype=complex, format="csr"), format="csr")
        return M
    Hhf = sp.csr_matrix((N, N), dtype=complex)
    for k, (I, A) in enumerate(nuclei):
        Ik = spin_ops(I)
        for b in range(3):
            Sb = sum(A[a, b] * S[a] for a in range(3))
            if np.abs(Sb).max() > 0:
                Hhf = Hhf + embed({0: Sb, k + 1: Ik[b]})
    Sz = [embed({0: S[a]}) for a in range(3)]
    rng = np.random.default_rng(seed)
    dirs = [np.array(v, float) for v in ([0, 0, 1], [1, 0, 0], [0, 1, 0])]
    while len(dirs) < ndir:
        v = rng.normal(size=3); dirs.append(v / np.linalg.norm(v))
    res = []
    for nv in dirs[:ndir]:
        H = Hhf + NU_E * sum(nv[a] * Sz[a] for a in range(3))
        if N <= 4096:
            ev = np.linalg.eigvalsh(H.toarray()); hi, lo = ev[-1], ev[0]
        else:
            hi = eigsh(H, k=1, which="LA", tol=1e-9, return_eigenvectors=False)[0]
            lo = eigsh(H, k=1, which="SA", tol=1e-9, return_eigenvectors=False)[0]
        res.append(hi - lo)
    res = np.array(res)
    return N, res.min(), res.mean(), res.max()

if __name__ == "__main__":
    nd = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    print(f"ν_e = {NU_E:.3f} MHz、磁場の向き {nd} 本（z, x, y と乱数）。ν_max は 最小/平均/最大 MHz")
    def show(lab, nuc):
        N, a, m, b = numax(nuc, nd)
        print(f"{lab:38s} 次元 {N:>9,d}  ν_max {a:7.2f} / {m:7.2f} / {b:7.2f}", flush=True)
    # 論文の検算
    F7 = ["N5", "N10", "H8", "H1'", "H1''", "H6"]   # 7核（H8 は3核）か要確認
    show("Trp 4核（HB1,HE1,NE1,HE3）論文 83.5", build(TRP, keep=["HB1", "HE1", "NE1", "HE3"]))
    show("Trp 12核 論文 106", build(TRP))
    show("FAD 15核 論文 116", build(FAD))
    if "--exact" in sys.argv:
        show("FAD 15核（等価核をまとめない）", build(FAD, exact=True))
