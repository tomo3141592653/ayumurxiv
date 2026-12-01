"""対角化せずに、ラジカル対の 75–85 MHz の帯の遷移の強さ（1状態あたり）を出す。
乱数ベクトル r で C(t) = r† U(t)† V U(t) V r ≈ Tr[U†VUV] = Σ_ij |V_ij|² e^{2πi(E_i−E_j)t} を時間発展で作り、
帯の窓（端を幅 σ のガウスでぼかした箱）のフーリエ変換と掛けて積分する: 帯の強さ = 2 Re ∫_0^∞ C(t) G(t) dt。
V は S_A+S_B の x,y,z の3成分（pair_fast.py と同じ重み）。ハミルトニアンの組み方は pair_fast.py と同じ。
使い方: SUBS=1H,14N python band_trace.py <FAD核数> <Trp核数> [--sigma 0.3] [--nvec 4] [--seed 1] [--lo 75 --hi 85] [--phase] [--elec] [--dtfac 1]
# no-test: 研究の使い捨ての計算
"""
import json, os, sys, time, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
GE = 28.025
RATIO = {'1H': (0.15351, 1.0), '14N': (-1.40275, 0.5)}
SUBS = os.environ.get('SUBS', '').split(',')
DT = np.array([[1.09, -12.12, 4.91], [-12.12, -7.80, 7.02], [4.91, 7.02, 6.71]])
def opt(name, d): return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else d
args = [a for i, a in enumerate(sys.argv[1:]) if not a.startswith('--') and not sys.argv[i].startswith('--')]
sigma, nvec, seed = opt('--sigma', 0.3), int(opt('--nvec', 4)), int(opt('--seed', 1))
lo, hi, dscale = opt('--lo', 75.0), opt('--hi', 85.0), opt('--dscale', 1.0)
def load(f, keep):
    nuc = []
    for k, v in json.load(open(f))['data'].items():
        T = np.array(v['hfc']) * GE; I = 1.0 if v['element'] == '14N' else 0.5
        key = -np.linalg.norm(T, 2) * I
        if v['element'] in SUBS: r, I = RATIO[v['element']]; T = T * r
        nuc.append((key, T, I))
    return [(T, I) for _, T, I in sorted(nuc, key=lambda t: t[0])[:keep]]
def sop(I):
    m = np.arange(I, -I - 1, -1); d = len(m); p = np.zeros((d, d))
    for i in range(1, d): p[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    return [sp.csr_matrix((p + p.T) / 2), sp.csr_matrix((p - p.T) / 2j), sp.csr_matrix(np.diag(m))]
A = load('leb23_fad.json', int(args[0])); B = load('leb23_trp.json', int(args[1]))
spins = [0.5, 0.5] + [I for _, I in A] + [I for _, I in B]
ops = [sop(s) for s in spins]; dims = [int(2 * s + 1) for s in spins]
def op(k, a):
    out = sp.identity(1, format='csr', dtype=complex)
    for j in range(len(spins)): out = sp.kron(out, ops[j][a] if j == k else sp.identity(dims[j], format='csr'), format='csr')
    return out
Bz = 0.05 * GE
H = Bz * (op(0, 2) + op(1, 2))
for e, nucs, off in [(0, A, 2), (1, B, 2 + len(A))]:
    Se = [op(e, a) for a in range(3)]
    for n, (T, _) in enumerate(nucs):
        In = [op(off + n, b) for b in range(3)]
        for a in range(3):
            for b in range(3):
                if abs(T[a, b]) > 1e-9: H = H + T[a, b] * (Se[a] @ In[b])
SA = [op(0, a) for a in range(3)]; SB = [op(1, a) for a in range(3)]
H = (H + dscale * sum(DT[a, b] * (SA[a] @ SB[b]) for a in range(3) for b in range(3))).tocsr()
V = [(SA[a] + SB[a]).tocsr() for a in range(3)]
N = H.shape[0]
# 時間の刻み: ナイキスト（固有値の幅の2倍の周波数まで）より細かく、窓は exp(-2π²σ²t²) が 1e-10 になる所まで
from scipy.sparse.linalg import eigsh
emax = abs(eigsh(H, 1, which='LA', return_eigenvectors=False)[0]); emin = abs(eigsh(H, 1, which='SA', return_eigenvectors=False)[0])
fmax = emax + emin
tmax = np.sqrt(np.log(1e10) / (2 * np.pi ** 2)) / sigma
dt = 1 / (4 * fmax) / opt('--dtfac', 1.0); nt = int(np.ceil(tmax / dt)) + 1
t = np.arange(nt) * dt
with np.errstate(divide='ignore', invalid='ignore'):
    box = np.where(t > 0, (np.exp(2j * np.pi * hi * t) - np.exp(2j * np.pi * lo * t)) / (2j * np.pi * t), hi - lo)
G = box * np.exp(-2 * np.pi ** 2 * sigma ** 2 * t ** 2)
wts = np.full(nt, dt); wts[0] = wts[-1] = dt / 2           # 台形則
rng = np.random.default_rng(seed); est = []; t0 = time.time()
for k in range(nvec):
    if '--phase' in sys.argv: r = np.exp(2j * np.pi * rng.random(N))   # 大きさ1・位相だけ乱数
    else: r = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
    if '--elec' in sys.argv:   # 電子の4状態は全部たどり、乱数は核の部分だけ（Lewis ほか 2016 と同じ分け方）
        nn = N // 4; rn = r[:nn]
        rs = [np.kron(np.eye(4)[e], rn) for e in range(4)]
    else: rs = [r]
    tot = 0j
    for r in rs:
        X = np.stack([r] + [V[a] @ r for a in range(3)], axis=1)   # [ψ, φx, φy, φz] を1刻みずつ同時に進める（軌跡は持たない）
        Hs = -2j * np.pi * dt * H
        for n in range(nt):
            if n: X = expm_multiply(Hs, X)
            C = sum(np.vdot(X[:, 0], V[a] @ X[:, 1 + a]) for a in range(3))
            tot += C * G[n] * wts[n]
    tot = 2 * tot.real
    est.append(tot / N)
    print(f'  vec {k}: {tot / N:.4e}  ({time.time() - t0:.0f} s)', flush=True)
est = np.array(est)
print(f'SUBS={SUBS} FAD{len(A)}・Trp{len(B)} 次元={N} σ={sigma} 帯{lo}–{hi} 刻み={nt} '
      f'帯の強さ/状態数={est.mean():.4e} ± {est.std(ddof=1) / np.sqrt(len(est)) if len(est) > 1 else float("nan"):.1e}（{len(est)}本）')
