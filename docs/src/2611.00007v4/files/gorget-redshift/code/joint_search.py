"""企画レビュー4回目（GO）の一手: 部位共通の補正を許容範囲の中で同時に格子探索し、主な指標の最小値と、その設定を個体ごとに出す。
つまみ（1羽の中で喉・頭頂・尾に共通）:
  dn  : メラニンの屈折率の実部のずれ。n(600nm) が 1.55〜1.75 に入る範囲（元の模型は 1.714）
  fa  : 空気層の空気の割合 0.6〜1.0（上の板の中身にも同じ値）
  cs  : 皮層の厚さの倍率 0〜1
  pt  : 上の板 0=通常の板（2mel+air）〜1=測定値
主ローブの確認: 窓 400〜800nm の最大の山が、300〜1300nm 全体の最大の山と同じかを記録する。違う場合は「判定不能」として別に数える。
"""
import itertools, math, sys, numpy as np
import table2_model as m
from residual_map import EMP
lams = np.arange(300, 1301, 2.0)
HI = {'gorget': 800}
def lobe(R, hi=800):
    win = (lams >= 400) & (lams <= hi)
    i = int(np.flatnonzero(win)[np.argmax(R[win])]); h = R[i]/2; a = b = i
    while a > 0 and R[a-1] > h: a -= 1
    while b < len(R)-1 and R[b+1] > h: b += 1
    w = R[a:b+1]; ok = abs(int(np.argmax(R)) - i) <= 3
    return float((lams[a:b+1]*w).sum()/w.sum()), ok
def colored(R, hi=800):
    """色の山があるか: 窓の中の最大が、窓の反射率の中央値の 2 倍以上（平らで色の無いスペクトルを外す）"""
    win = (lams >= 400) & (lams <= hi)
    import os
    return R[win].max() >= float(os.environ.get('COLOR_K', '2'))*np.median(R[win])
n_orig = m.n_mel
P = ('gorget', 'crown', 'tail')
def cents(sp, dn, fa, cs, pt):
    m.n_mel = lambda l: n_orig(l) + dn
    out = {}
    for p in P:
        air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
        top = (2*mel + air) + pt*(ptt - (2*mel + air))
        out[p] = lobe(hi=HI.get(p, 800), R=m.refl(lams, m.stack(air, max(cs*cor, 0.001), ker, lay, mel, top, fa=fa, fa_top=fa)))
    m.n_mel = n_orig
    return out
def metric(sp, c):
    q = {p: c[p][0]/EMP[(sp, p)] for p in P}
    return q['gorget']/math.sqrt(q['crown']*q['tail']), q
if '--gorget-hi' in sys.argv:
    i = sys.argv.index('--gorget-hi'); HI['gorget'] = int(sys.argv[i+1]); del sys.argv[i:i+2]
n600 = n_orig(600.0).real
DN = np.linspace(1.55 - n600, 1.75 - n600, 5); FA = np.linspace(0.6, 1.0, 5); CS = (0.0, 0.5, 1.0); PT = (0.0, 0.5, 1.0)
for sp in ((sys.argv[1:] or ('branickii', 'hybrid', 'gularis')) if __name__ == '__main__' else ()):
    rows = []
    for dn, fa, cs, pt in itertools.product(DN, FA, CS, PT):
        c = cents(sp, dn, fa, cs, pt)
        g, q = metric(sp, c)
        rows.append((g, all(v[1] for v in c.values()), dn, fa, cs, pt, q))
    ok = [r for r in rows if r[1]]
    best = min(ok, key=lambda r: r[0]); worst = max(ok, key=lambda r: r[0])
    print(f'{sp}: 格子 {len(rows)} 点（主ローブ一致 {len(ok)}）  最小 {best[0]:.3f}（n600={n600+best[2]:.2f} fa={best[3]:.1f} 皮層×{best[4]} 上の板 {best[5]}）'
          f'  そのときの模型÷実測 喉 {best[6]["gorget"]:.3f} 頭頂 {best[6]["crown"]:.3f} 尾 {best[6]["tail"]:.3f}  最大 {worst[0]:.3f}', flush=True)
    bad = [r for r in rows if not r[1]]
    if bad: print(f'   主ローブ不一致 {len(bad)} 点の指標の範囲 {min(r[0] for r in bad):.3f}〜{max(r[0] for r in bad):.3f}', flush=True)
