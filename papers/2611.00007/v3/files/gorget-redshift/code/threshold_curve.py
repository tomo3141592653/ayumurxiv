"""英語版の査読（11/30）の任意の提案: 判定の線 1.024 を動かすと、2羽（雑種と gularis）がともに線以下になる試行の割合がどう変わるかを、
頭頂と尾の幾何平均・頭頂だけの両方で出す。control_only_pair.py と同じ乱数の種 29・同じ標本の作り方で、試行ごとの最小を保存して線を後から動かす。
    EMP_SOURCE=dryad_ref python threshold_curve.py 100 0.05   → ../threshold_curve_<src>_sd<SD>.npz と表
"""
import os, sys, numpy as np
import unify_window as U
import dryad_emp as _D
SE = _D.se_table()
N = int(sys.argv[1]); SD = float(sys.argv[2]); rng = np.random.default_rng(29)
PAIR = ('hybrid', 'gularis'); src = os.environ.get('EMP_SOURCE', 'dryad_ref')

def mins(mod, e, tol=0.20):
    q = mod[:, :, 0]/e[None, :, 0]
    both = (np.abs(q[:, 1]-1) <= tol) & (np.abs(q[:, 2]-1) <= tol)
    g = q[:, 0]/np.sqrt(q[:, 1]*q[:, 2]); c = q[:, 0]/q[:, 1]
    okc = np.isfinite(c) & (np.abs(q[:, 1]-1) <= tol); okg = np.isfinite(g) & both
    return (g[okg].min() if okg.any() else np.nan), (c[okc].min() if okc.any() else np.nan)

M = np.full((N, 2, 2), np.nan)   # 試行 × 個体 × (geo, crown)
for t in range(N):
    for j, sp in enumerate(PAIR):
        sc = 1 + SD*rng.normal(size=3)
        mod = U.model_table(sp, sc); e = U.EMP[sp].copy()
        if src == 'dryad_mean': e[:, 0] = e[:, 0] + rng.normal(0, SE[sp])
        elif src == 'dryad_boot':
            ids = sorted({k[2] for k in _D.SPEC if k[0] == sp and k[1] == 'gorget'})
            pick = [ids[i] for i in rng.integers(0, len(ids), len(ids))]
            e = np.array([_D.P_W(np.mean([_D.SPEC[(sp, pt, i)] for i in pick], axis=0)) for pt in U.P])
        M[t, j] = mins(mod, e)
np.savez(f'../threshold_curve_{src}_sd{SD}.npz', M=M)
print(f'{src} 寸法の誤差 {SD:.0%} {N}試行（雑種と gularis）: 線を動かしたときの「2羽とも線以下」の割合')
print('線      頭頂と尾  頭頂だけ')
for thr in (0.90, 0.95, 1.00, 1.024, 1.05, 1.10, 1.15, 1.20):
    f = [np.mean(np.all(M[:, :, k] <= thr, axis=1)) for k in (0, 1)]
    print(f'{thr:.3f}   {f[0]:6.0%}   {f[1]:6.0%}')
