"""小さなラジカル対（Leberecht 2023 のテンソル）を疎行列で組んで全対角化し、電波（S_A+S_B）がつなぐ遷移の強さの分布を出す。
pair_check_leb.py と同じ計算を、行列を疎で組んで速くしたもの。
使い方: SUBS=1H,14N python pair_fast.py <FADの核数> <Trpの核数> [Dの倍率=1] [--thr 75]
重み: 遷移 i→j の強さ = Σ_a |<i|S_Aa+S_Ba|j>|²（a=x,y,z）
# no-test: 研究の使い捨ての計算"""
import json, os, sys, numpy as np, scipy.sparse as sp
GE = 28.025
RATIO = {'1H': (0.15351, 1.0), '14N': (-1.40275, 0.5)}
SUBS = os.environ.get('SUBS', '').split(',')
DT = np.array([[1.09, -12.12, 4.91], [-12.12, -7.80, 7.02], [4.91, 7.02, 6.71]])   # SI 表 S3（MHz）
def load(f, keep):
    nuc = []
    for k, v in json.load(open(f))['data'].items():
        T = np.array(v['hfc']) * GE; I = 1.0 if v['element'] == '14N' else 0.5
        key = -np.linalg.norm(T, 2) * I   # 核の選び方は置換前の強さで決める（天然と置換で同じ核を使う）
        if v['element'] in SUBS: r, I = RATIO[v['element']]; T = T * r
        nuc.append((key, T, I))
    return [(T, I) for _, T, I in sorted(nuc, key=lambda t: t[0])[:keep]]
def sop(I):
    m = np.arange(I, -I - 1, -1); d = len(m); p = np.zeros((d, d))
    for i in range(1, d): p[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    return [sp.csr_matrix((p + p.T) / 2), sp.csr_matrix((p - p.T) / 2j), sp.csr_matrix(np.diag(m))]
args = [a for a in sys.argv[1:] if not a.startswith('--')]
thr = float(sys.argv[sys.argv.index('--thr') + 1]) if '--thr' in sys.argv else 75.0
A = load('leb23_fad.json', int(args[0])); B = load('leb23_trp.json', int(args[1]))
dscale = float(args[2]) if len(args) > 2 else 1.0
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
if dscale:
    SA = [op(0, a) for a in range(3)]; SB = [op(1, a) for a in range(3)]
    H = H + dscale * sum(DT[a, b] * (SA[a] @ SB[b]) for a in range(3) for b in range(3))
w, V = np.linalg.eigh(H.toarray())
def span(nucs):   # ラジカル1個の幅
    sub = [0.5] + [I for _, I in nucs]; o = [sop(s) for s in sub]; dd = [int(2 * s + 1) for s in sub]
    def p(k, a):
        out = sp.identity(1, format='csr', dtype=complex)
        for j in range(len(sub)): out = sp.kron(out, o[j][a] if j == k else sp.identity(dd[j], format='csr'), format='csr')
        return out
    h = Bz * p(0, 2)
    for n, (T, _) in enumerate(nucs):
        for a in range(3):
            for b in range(3): h = h + T[a, b] * (p(0, a) @ p(1 + n, b))
    e = np.linalg.eigvalsh(h.toarray()); return e[-1] - e[0]
sA, sB = span(A), span(B)
Wt = np.zeros((len(w), len(w)))
for a in range(3):
    M = V.conj().T @ ((op(0, a) + op(1, a)) @ V); Wt += np.abs(M) ** 2
iu = np.triu_indices(len(w), 1)
fq = np.abs(w[iu[1]] - w[iu[0]]); it = Wt[iu]
o = np.argsort(fq); fq, it = fq[o], it[o]
cum = np.cumsum(it) / it.sum()
f99 = fq[np.searchsorted(cum, 0.99)]; f999 = fq[np.searchsorted(cum, 0.999)]
above = it[fq > thr].sum() / it.sum(); aboveA = it[fq > max(sA, sB) + 1e-6].sum() / it.sum()
band = it[(fq > 75) & (fq <= 85)].sum(); N = len(w)
print(f'帯75–85の強さ/状態数={band / N:.4e} 非対角の総和/状態数={it.sum() / N:.4f} 帯の割合={band / it.sum():.4e} 85より上/状態数={it[fq > 85].sum() / N:.3e}')
print(f'SUBS={SUBS} FAD{len(A)}・Trp{len(B)} D倍率={dscale} 次元={len(w)} 幅FAD={sA:.3f} 幅Trp={sB:.3f} '
      f'強さ99%={f99:.3f} 99.9%={f999:.3f} 大きい方の幅より上の強さ={aboveA:.2e} {thr}MHzより上の強さ={above:.2e}')
if os.environ.get('HISTOUT'):   # 図のために、周波数と遷移の強さの生の組を残す（帯の集計は上と同じ値から）
    np.savez(os.environ['HISTOUT'], fq=fq, it=it, N=N, spanA=sA, spanB=sB)
