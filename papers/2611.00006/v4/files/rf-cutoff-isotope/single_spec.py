"""ラジカル1個の電波の遷移の強さを帯ごとに出す（双極子なし）。双極子なしの対では、対の1状態あたりの強さ = FAD の1状態あたり + Trp の1状態あたり。
使い方: SUBS=1H,14N python single_spec.py leb23_fad.json <核の数>
強さ: 遷移 i<j の Σ_a |<i|S_a|j>|²、ラジカルの状態数 N で割る
# no-test: 研究の使い捨ての計算"""
import json, os, sys, numpy as np, scipy.sparse as sp
GE = 28.025; Bz = 0.05 * GE
RATIO = {'1H': (0.15351, 1.0), '14N': (-1.40275, 0.5)}
SUBS = os.environ.get('SUBS', '').split(',')
f, keep = sys.argv[1], int(sys.argv[2])
nuc = []
for k, v in json.load(open(f))['data'].items():
    T = np.array(v['hfc']) * GE; I = 1.0 if v['element'] == '14N' else 0.5
    if v['element'] in SUBS: r, I = RATIO[v['element']]; T = T * r
    nuc.append((T, I))
nuc = sorted(nuc, key=lambda t: -np.linalg.norm(t[0], 2) * t[1])[:keep]
def sop(I):
    m = np.arange(I, -I - 1, -1); d = len(m); p = np.zeros((d, d))
    for i in range(1, d): p[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    return [sp.csr_matrix((p + p.T) / 2), sp.csr_matrix((p - p.T) / 2j), sp.csr_matrix(np.diag(m))]
spins = [0.5] + [I for _, I in nuc]; ops = [sop(s) for s in spins]; dims = [int(2 * s + 1) for s in spins]
def op(k, a):
    out = sp.identity(1, format='csr', dtype=complex)
    for j in range(len(spins)): out = sp.kron(out, ops[j][a] if j == k else sp.identity(dims[j], format='csr'), format='csr')
    return out
S = [op(0, a) for a in range(3)]
H = Bz * S[2]
for n, (T, _) in enumerate(nuc):
    In = [op(1 + n, b) for b in range(3)]
    H = H + sum(T[a, b] * (S[a] @ In[b]) for a in range(3) for b in range(3) if abs(T[a, b]) > 1e-9)
w, V = np.linalg.eigh(H.toarray()); N = len(w)
Wt = sum(np.abs(V.conj().T @ (S[a] @ V)) ** 2 for a in range(3))
iu = np.triu_indices(N, 1); fq = np.abs(w[iu[1]] - w[iu[0]]); it = Wt[iu]
bands = [(0, 50), (50, 75), (75, 85), (85, 100), (100, 116), (116, 1e9)]
print(f'{f} SUBS={SUBS} 核{len(nuc)} 状態数={N} 幅={w[-1]-w[0]:.3f} 非対角の和/N={it.sum()/N:.4f} ' +
      ' '.join(f'{a}–{b if b < 1e8 else "∞"}:{it[(fq > a) & (fq <= b)].sum()/N:.4e}' for a, b in bands))
