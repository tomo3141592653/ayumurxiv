"""Dryad の SI_color_dataset.csv（個体ごとの反射スペクトル、300〜700nm、1nm刻み）から、実測の山の位置を計算する。
今まで図4を画素から読んでいた値（read_fig4.py、±10〜15nm）を、本物の数値で置き換えて比べる。
最高点 P は 420〜700nm の最大点。重心 W は最高点の両側で半分の高さまで（区間の端で切れたら端まで）の反射率の重み付き平均。"""
import csv, collections, statistics as st, numpy as np
rows = list(csv.reader(open('../src/dryad/SI_color_dataset.csv')))
hdr, data = rows[0], rows[1:]
wl = np.array([float(r[0]) for r in data])
SPEC = {}
for j, h in enumerate(hdr[1:], 1):
    sp = h.split('_'); SPEC[(sp[3], sp[2], '_'.join(sp[:2]))] = np.array([float(r[j]) for r in data])
def P_W(y, lo=420, hi=700):
    m = (wl >= lo) & (wl <= hi); x, v = wl[m], y[m]
    i = int(np.argmax(v)); pk = x[i]; h = v[i]/2
    a = i
    while a > 0 and v[a-1] >= h: a -= 1
    b = i
    while b < len(v)-1 and v[b+1] >= h: b += 1
    w = v[a:b+1]; return float(pk), float((x[a:b+1]*w).sum()/w.sum())
if __name__ == '__main__':
    REF = {'branickii': 'FMNH_67693', 'hybrid': 'FMNH_511084', 'gularis': 'FMNH_286879'}
    import unify_window as U
    print('（画素から読んだ値）→（Dryad の同じ個体の値）、最高点 P / 重心 W')
    for sp in U.SP:
        for pi, p in enumerate(U.P):
            y = SPEC[(sp, p, REF[sp])]; P, W = P_W(y)
            print(f'{sp:9s}{p:7s} 画素 {U.EMP[sp][pi,0]:.0f}/{U.EMP[sp][pi,1]:.0f}  Dryad {REF[sp]} {P:.0f}/{W:.0f}')
    print('\n個体ごとの最高点の分布（部位別、n・平均・標準偏差・基準の1個体の位置）')
    for sp in U.SP:
        for p in U.P:
            vs = [(k[2], P_W(v)[0]) for k, v in SPEC.items() if k[0] == sp and k[1] == p]
            a = np.array([x[1] for x in vs]); ref = [x[1] for x in vs if x[0] == REF[sp]][0]
            sd = a.std(ddof=1) if len(a) > 1 else float('nan')
            z = (ref - a.mean())/sd if len(a) > 1 else float('nan')
            print(f'{sp:9s}{p:7s} n={len(a):2d} 平均{a.mean():.0f} sd{sd:.0f} 基準個体{ref:.0f}（平均から {z:+.1f}sd）')


def se_table(species=('branickii', 'hybrid', 'gularis'), parts=('gorget', 'crown', 'tail')):
    """種×部位の、個体の最高点の平均の標準誤差（sd/√n）。n=1 の雑種は、他の2種の同じ部位の標準偏差の平均を使う"""
    sd, n = {}, {}
    for sp in species:
        for p in parts:
            a = np.array([P_W(v)[0] for k, v in SPEC.items() if k[0] == sp and k[1] == p])
            n[(sp, p)] = len(a); sd[(sp, p)] = a.std(ddof=1) if len(a) > 1 else None
    out = {}
    for sp in species:
        row = []
        for p in parts:
            if sd[(sp, p)] is None:
                others = [sd[(o, p)] for o in species if sd[(o, p)] is not None]
                row.append(float(np.mean(others)))      # n=1 は仮の標準偏差。標準誤差ではなく標準偏差のまま使う（控えめでない側）
            else:
                row.append(float(sd[(sp, p)]/np.sqrt(n[(sp, p)])))
        out[sp] = np.array(row)
    return out
