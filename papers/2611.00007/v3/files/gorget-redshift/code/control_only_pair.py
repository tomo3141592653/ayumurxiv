"""査読9回目（11/30）の任意の提案: 対照部位の効き目を、尾の端の判定保留の効き目から切り分ける。
両方の指標（頭頂と尾の幾何平均／頭頂だけ）で判定できる雑種と gularis の2個体だけに絞り、
同じ誤差の標本（同じ寸法の倍率・同じ実測）で2つの指標を両方計算して比べる。
数えるのは「2個体とも線 1.024 以下」の試行の数と、個体ごとに線以下になった試行の数。
    EMP_SOURCE=dryad_ref python control_only_pair.py 100 0.05
"""
import os, sys, math, numpy as np
import unify_window as U
import dryad_emp as _D
SE = _D.se_table()
N = int(sys.argv[1]); SD = float(sys.argv[2]); rng = np.random.default_rng(29)
PAIR = ('hybrid', 'gularis')
src = os.environ.get('EMP_SOURCE', 'dryad_ref')

def metric(mod, e, kind, tol=0.20):
    """geo: 頭頂と尾の幾何平均（頭頂・尾とも ±tol）。crown: 頭頂だけ（頭頂だけ ±tol）。
    crown_common: 頭頂だけの比を、geo と同じ設定の集合（頭頂・尾とも ±tol）で最小化（査読10回目: 分母と制約の効き目を分ける）"""
    q = mod[:, :, 0]/e[None, :, 0]
    both = (np.abs(q[:, 1]-1) <= tol) & (np.abs(q[:, 2]-1) <= tol)
    if kind == 'geo': g = q[:, 0]/np.sqrt(q[:, 1]*q[:, 2]); ok = np.isfinite(g) & both
    elif kind == 'crown': g = q[:, 0]/q[:, 1]; ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol)
    else: g = q[:, 0]/q[:, 1]; ok = np.isfinite(g) & both
    ADMIT[kind].append(int(ok.sum()))
    return float(g[ok].min()) if ok.any() else np.nan

ADMIT = {'geo': [], 'crown': [], 'crown_common': []}
both = {'geo': 0, 'crown': 0, 'crown_common': 0}; each = {k: {sp: 0 for sp in PAIR} for k in both}; undecided = {k: 0 for k in both}
for t in range(N):
    below = {k: [] for k in both}
    for sp in PAIR:
        sc = 1 + SD*rng.normal(size=3)
        mod = U.model_table(sp, sc)
        e = U.EMP[sp].copy()
        if src == 'dryad_mean': e[:, 0] = e[:, 0] + rng.normal(0, SE[sp])
        elif src == 'dryad_boot':
            ids = sorted({k[2] for k in _D.SPEC if k[0] == sp and k[1] == 'gorget'})
            pick = [ids[j] for j in rng.integers(0, len(ids), len(ids))]
            e = np.array([_D.P_W(np.mean([_D.SPEC[(sp, pt, i)] for i in pick], axis=0)) for pt in U.P])
        if e[2, 0] >= 695: undecided['geo'] += 1
        for k in both:
            g = metric(mod, e, k)
            ok = np.isfinite(g) and g <= 1.024
            below[k].append(ok); each[k][sp] += int(ok)
    for k in both: both[k] += int(all(below[k]))
print(f'{src} 寸法の誤差 {SD:.0%} {N}試行（雑種と gularis、同じ誤差の標本）')
for k, lab in (('geo', '頭頂と尾の幾何平均'), ('crown', '頭頂だけ'), ('crown_common', '頭頂だけ（頭頂・尾とも±20%の共通の集合）')):
    a = np.array(ADMIT[k]); print(f'  {lab}: 2個体とも線以下 {both[k]}件  雑種 {each[k]["hybrid"]}件・gularis {each[k]["gularis"]}件  採用された設定の数 中央値 {int(np.median(a))}・最小 {a.min()}・採用なし {int((a==0).sum())}（個体×試行）')
print(f'  尾の実測の最高点が端（695nm 以上）になった個体×試行: {undecided["geo"]}')
