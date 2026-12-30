"""FAD•−–TrpH•+ の対の RF 遷移の強さ。D テンソル・Trp の向き・磁場の向き・核の組を自由に替えられる。
単位は MHz。強さは 2611.00006 と同じ Σ_{i<j, 帯} Σ_a |<i|S_Aa+S_Ba|j>|² / 状態数。
# no-test: 研究の計算。既存の pair_fast.py の値と reproduce.py で突き合わせる"""
import json, os, numpy as np, scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))
GE = 28.025
RATIO = {'1H': (0.15351, 1.0), '14N': (-1.40275, 0.5)}
# Wong et al. 2021 SI 表 S3（ClCry4a 6PU0、FAD 主軸系、点双極子）
DC = np.array([[1.090, -12.121, 4.905], [-12.121, -7.802, 7.024], [4.905, 7.024, 6.712]])
DD = np.array([[2.417, -6.154, 1.412], [-6.154, -7.176, 2.890], [1.412, 2.890, 4.760]])
# Wong et al. 2021 SI 表 S2（向き合わせ用）
WCN1 = np.array([[-1.484, 1.644, -1.290], [1.644, 15.819, -15.828], [-1.290, -15.828, 12.699]])
WCH1 = np.array([[-28.050, 5.778, 5.416], [5.778, -12.375, 8.612], [5.416, 8.612, -9.878]])
WDN1 = np.array([[-1.774, 0.395, 0.022], [0.395, 29.817, 3.871], [0.022, 3.871, -1.008]])
WDH1 = np.array([[-19.530, 1.735, -14.347], [1.735, -19.719, -0.742], [-14.347, -0.742, -11.053]])
BAND = (75.0, 85.0)
KAPPA = 104.08   # μ0 g² μB²/(4π h)·2 [MHz nm³]: 軸方向の固有値 = −KAPPA/r³

def point_dipole(r_nm, n):
    n = np.asarray(n, float) / np.linalg.norm(n)
    return KAPPA / 2 / r_nm**3 * (np.eye(3) - 3 * np.outer(n, n))

def order(which):
    d = json.load(open(f'{HERE}/leb23_{which}.json'))['data']
    k = lambda v: -np.linalg.norm(np.array(v['hfc']) * GE, 2) * (1.0 if v['element'] == '14N' else 0.5)
    return sorted(d, key=lambda n: k(d[n]))

def nuclei(which, keep, label=True, rot=None, unlabelled=()):
    """keep: 個数か名前の列。label: 2H+15N に替える。unlabelled: 替え残す核の名前"""
    d = json.load(open(f'{HERE}/leb23_{which}.json'))['data']
    names = order(which)[:keep] if isinstance(keep, int) else keep
    out = []
    for n in names:
        T = np.array(d[n]['hfc']) * GE; I = 1.0 if d[n]['element'] == '14N' else 0.5
        if label and n not in unlabelled: r, I = RATIO[d[n]['element']]; T = T * r
        if rot is not None: T = rot @ T @ rot.T
        out.append((T, I))
    return out

def sop(I):
    m = np.arange(I, -I - 1, -1); d = len(m); p = np.zeros((d, d))
    for i in range(1, d): p[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    return [sp.csr_matrix((p + p.T) / 2, dtype=complex), sp.csr_matrix((p - p.T) / 2j), sp.csr_matrix(np.diag(m), dtype=complex)]

def single(nuc, B):
    """ラジカル1個: (H, [Sx,Sy,Sz])、B は磁場ベクトル（MHz）"""
    dn = [int(2 * I + 1) for _, I in nuc]; N = int(np.prod(dn)) if dn else 1
    S = [sp.kron(s, sp.identity(N), format='csr') for s in sop(0.5)]
    H = sum(B[a] * S[a] for a in range(3)); s2 = sop(0.5)
    for k, (T, I) in enumerate(nuc):
        L = int(np.prod(dn[:k])); R = int(np.prod(dn[k + 1:])); J = sop(I)
        for b in range(3):
            Ib = sp.kron(sp.kron(sp.identity(L), J[b]), sp.identity(R), format='csr')
            H = H + sp.kron(sum(T[a, b] * s2[a] for a in range(3)), Ib, format='csr')
    return H, S

def pair(A, B_, D, B):
    HA, SA = single(A, B); HB, SB = single(B_, B); nA, nB = HA.shape[0], HB.shape[0]
    iA, iB = sp.identity(nA, format='csr'), sp.identity(nB, format='csr')
    H = sp.kron(HA, iB, format='csr') + sp.kron(iA, HB, format='csr')
    for a in range(3):
        for b in range(3):
            if abs(D[a, b]) > 1e-12: H = H + D[a, b] * sp.kron(SA[a], SB[b], format='csr')
    return H, [sp.kron(s, iB, format='csr') for s in SA], [sp.kron(iA, s, format='csr') for s in SB]

def span(nuc, B):
    e = np.linalg.eigvalsh(single(nuc, B)[0].toarray()); return e[-1] - e[0]

def field(n=(0, 0, 1)):
    n = np.asarray(n, float); return 0.05 * GE * n / np.linalg.norm(n)

def spectrum(A, B_, D, B, eq1=False):
    """全対角化。(周波数, 強さ, 状態数)。eq1=True で Leberecht 2023 式1の重み（磁場に垂直な成分だけ、|ΔP_S| 倍）も返す"""
    H, SA, SB = pair(A, B_, D, B); w, V = np.linalg.eigh(H.toarray()); N = len(w); iu = np.triu_indices(N, 1)
    fq = np.abs(w[iu[1]] - w[iu[0]]); M = [V.conj().T @ ((SA[a] + SB[a]) @ V) for a in range(3)]
    W = sum(np.abs(m)**2 for m in M); it = W[iu]
    if not eq1: return fq, it, N
    u = B / np.linalg.norm(B); par = np.abs(sum(u[a] * M[a] for a in range(3)))**2
    PS = 0.25 * sp.identity(N) - sum(SA[a] @ SB[a] for a in range(3))
    ps = np.real(np.einsum('ij,ij->j', V.conj(), PS @ V))
    # 式1は垂直2方向の平均（hist_pair.py と同じ規格）
    return fq, it, N, ((W - par)[iu] / 2 * np.abs(ps[iu[0]] - ps[iu[1]]))

def band(fq, it, N, lo=BAND[0], hi=BAND[1]):
    return it[(fq > lo) & (fq <= hi)].sum() / N

def rotation_CtoD():
    """TrpC の向き → TrpD の向き。N1・H1 の二つのテンソルを同時に合わせる回転"""
    from scipy.optimize import minimize
    from scipy.spatial.transform import Rotation as R
    f = lambda v: sum(np.sum((R.from_rotvec(v).as_matrix() @ a @ R.from_rotvec(v).as_matrix().T - b)**2) for a, b in ((WCN1, WDN1), (WCH1, WDH1)))
    rng = np.random.default_rng(0); sols = []
    for _ in range(60):
        r = minimize(f, R.random(random_state=rng.integers(1 << 30)).as_rotvec(), method='BFGS')
        M = R.from_rotvec(r.x).as_matrix()
        if r.fun < 1 and not any(np.allclose(M, s[1], atol=1e-2) for s in sols): sols.append((r.fun, M))
    return sorted(sols, key=lambda s: s[0])
