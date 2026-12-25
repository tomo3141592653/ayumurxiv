"""ラジカル1個（電子1つ＋核）のスピンハミルトニアン H = gμ(B·S) + Σ S·A_i·I_i の最高と最低の固有値を Lanczos で出す。
超微細テンソルは RadicalPy（MIT）同梱の値（mT）。単位は MHz（電子の磁気回転比 28.025 MHz/mT）。
使い方: python span.py radicalpy_flavin_anion.json [B_mT=0.05] [--sub H:D,14N:15N]
# no-test: 研究の使い捨ての計算"""
import json, sys, numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
GE = 28.025   # MHz/mT（自由電子に近い g）
RATIO = {('1H', 'D'): (0.15351, 1.0), ('14N', '15N'): (-1.40275, 0.5)}   # γ比、置換後のスピン
f = sys.argv[1]; B = float(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 0.05
subs = []
if '--sub' in sys.argv:
    subs = [tuple(x.split(':')) for x in sys.argv[sys.argv.index('--sub') + 1].split(',')]
nuc = []
for k, v in json.load(open(f))['data'].items():
    A = np.array(v['hfc']); I = 1.0 if v['element'] == '14N' else 0.5
    el = v['element']
    for a, b in subs:
        key = (el, b) if el.endswith(a) or el == a else None
        if (el, b) in RATIO and (el.endswith(a) or el == a):
            r, I = RATIO[(el, b)]; A = A * r
    nuc.append((k, A * GE, I))
NDIR = [float(t) for t in sys.argv[sys.argv.index('--dir') + 1].split(',')] if '--dir' in sys.argv else [0, 0, 1.0]   # 磁場の向き（単位ベクトル）
NDIR = list(np.array(NDIR) / np.linalg.norm(NDIR))
keep = int(sys.argv[sys.argv.index('--keep') + 1]) if '--keep' in sys.argv else len(nuc)
nuc = sorted(nuc, key=lambda t: -np.linalg.norm(t[1], 2) * t[2])[:keep]   # 強い順に上位 keep 個
def spinops(I):
    m = np.arange(I, -I - 1, -1); d = len(m)
    sz = np.diag(m); sp = np.zeros((d, d))
    for i in range(1, d): sp[i - 1, i] = np.sqrt(I * (I + 1) - m[i] * (m[i] + 1))
    return [(sp + sp.T) / 2, (sp - sp.T) / 2j, sz]
S = spinops(0.5); dims = [2] + [int(2 * I + 1) for _, _, I in nuc]; N = int(np.prod(dims))
ops = [spinops(I) for _, _, I in nuc]
def apply(op, ax, x):   # 軸 ax に行列 op を当てる
    return np.moveaxis(np.tensordot(op, x, axes=([1], [ax])), 0, ax)
def H(v):
    x = v.reshape(dims).astype(complex); y = sum(GE * B * NDIR[a] * apply(S[a], 0, x) for a in range(3) if NDIR[a])
    for n, (_, A, _) in enumerate(nuc):
        for a in range(3):
            Sx = apply(S[a], 0, x)
            for b in range(3):
                if abs(A[a, b]) > 1e-9: y = y + A[a, b] * apply(ops[n][b], n + 1, Sx)
    return y.reshape(-1)
L = LinearOperator((N, N), matvec=H, dtype=complex)
if '--spin' in sys.argv:   # 端の固有ベクトルで電子スピンの期待値 <S> を出す（双極子の一次のずれの見積もり用）
    (hi,), vh = eigsh(L, k=1, which='LA', tol=1e-6); (lo,), vl = eigsh(L, k=1, which='SA', tol=1e-6)
    def sexp(v):
        x = v[:, 0].reshape(dims); return np.array([np.vdot(x, apply(S[a], 0, x)).real for a in range(3)])
    sh, sl = sexp(vh), sexp(vl)
    print('<S>最高', sh.round(4), '<S>最低', sl.round(4), '|差|', round(float(np.linalg.norm(sh - sl)), 4))
    for lam, vv in [(hi, vh[:, 0]), (lo, vl[:, 0])]:   # 残差 ‖Hv−λv‖ は固有値の誤差の上界（エルミートなので最も近い固有値との差 ≤ 残差）
        print('残差', f'{np.linalg.norm(H(vv) - lam * vv) / np.linalg.norm(vv):.2e}', 'MHz')
else:
    hi = eigsh(L, k=1, which='LA', tol=1e-6, return_eigenvectors=False)[0]
    lo = eigsh(L, k=1, which='SA', tol=1e-6, return_eigenvectors=False)[0]
print(f'{f} B={B}mT subs={subs} keep={keep} 次元={N} 最高={hi:.3f} 最低={lo:.3f} 幅={hi-lo:.3f} MHz')
