"""反証条件「2羽以上が線 1.024 を割る」を、1回の標本で3羽まとめて判定する（unify_window.py の最高点どうし P、頭頂・尾 ±20%）。
寸法の誤差は個体ごとに独立（別個体の TEM）、部位間の相関 ρ。読み取り σ=7nm。標本ごとに 360 点を探し直す。"""
import os, sys, math, numpy as np
import unify_window as U
import dryad_emp as _D
SE = _D.se_table()
N = int(sys.argv[1]); rho = float(sys.argv[2]); SD = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05; rng = np.random.default_rng(23); TRAIT = '--trait' in sys.argv
cnt = []; jd = []
for t in range(N):
    below = 0; judged = 0
    for sp in U.SP:
        z = rng.normal()
        if TRAIT: sc = [1 + SD*rng.normal(size=6) for _ in range(3)]  # 部位ごと・特徴ごとに独立
        else: sc = 1 + SD*(math.sqrt(rho)*z + math.sqrt(1-rho)*rng.normal(size=3))
        mod = U.model_table(sp, sc)
        e = U.EMP[sp].copy()
        if os.environ.get('EMP_SOURCE') == 'dryad_boot':
            # 個体を単位に、全部位をまとめて復元抽出して平均スペクトルを作り直す（雑種は1個体なので固定）
            ids = sorted({k[2] for k in _D.SPEC if k[0] == sp and k[1] == 'gorget'})
            pick = [ids[j] for j in rng.integers(0, len(ids), len(ids))]
            e = np.array([_D.P_W(np.mean([_D.SPEC[(sp, pt, i)] for i in pick], axis=0)) for pt in U.P])
        if os.environ.get('EMP_SOURCE') in ('dryad_ref', 'dryad_boot'): pass                     # 同じ個体の数値そのもの。読み取りの誤差は無い
        elif os.environ.get('EMP_SOURCE') == 'dryad_mean': e[:, 0] = e[:, 0] + rng.normal(0, SE[sp])   # 個体の平均の標準誤差
        else: e[:, 0] = e[:, 0] + rng.normal(0, 7, 3)                            # 従来: 画素読みの誤差 7nm
        g = U.best(mod, e, 0, 0.20)[0]
        below += int(np.isfinite(g) and g <= 1.024); judged += int(np.isfinite(g))
    cnt.append(below); jd.append(judged)
    if (t+1) % 50 == 0:
        c = np.array(cnt); print(f'寸法{SD:.0%}{"（特徴ごと独立）" if TRAIT else ""} ρ={rho} {t+1}試行: 線以下の羽数 0/1/2/3 = {[int((c==k).sum()) for k in range(4)]}  2羽以上 {int((c>=2).sum())}件  判定可能な羽数 平均 {np.mean(jd):.2f}（3羽 {int((np.array(jd)==3).sum())}試行・2羽 {int((np.array(jd)==2).sum())}試行）', flush=True)
