"""§5: 2,257 本の木の高さの分布を、創始頂点の深さと変動環境のガルトン・ワトソン近似で予測する。
- 深さ j の平均桁数 D_j は、木の段ごとのログ（各段の頂点数 n と最小・最大桁数）から n で重み付けた (mind+maxd)/2 の平均。
  使った木が尽きた先は §5.1 の漸化式 D_{j+1} = D_j + log10 D_j + log10(9/2) で延ばす。
- 生存確率 p = [1/μ_h + Σ_k c_k/μ_k]^{-1}。c_k は σ²/2（v3 の原稿）か Kersting の式 (7) の E[X(X−1)]/(2 m_k²) = (σ² + m_k² − m_k)/(2 m_k²)。
- 保留検証: 訓練側の木だけで D_j と κ を決め、もう一方の木で予測/実測を出す。
使い方: uv run python heights_model.py"""
import math
import numpy as np
from collections import Counter

O = 'out/'
S2 = 0.93
TAB = [5, 10, 20, 50, 100, 200, 400, 800]
NMAX = 1300
KAPS = [round(0.1 * i, 1) for i in range(0, 31)]


def levels(fn):
    r = []
    for l in open(fn):
        p = l.split()
        if p and p[0] == 'L':
            r.append((int(p[1]), int(p[3]), int(p[7]), int(p[9])))
    return r


trees = []
for l in open(O + 'roots_b10_founders.txt'):
    p = l.split()
    if l[0] == '#' or p[1] in ('cls1', 'inf'):
        continue
    trees.append((int(p[0]), int(p[1]), None if p[4] == '-' else [int(x) for x in p[4].split(',')]))
import gzip
logs = {}
for l in gzip.open(O + 'roots_b10_levels.txt.gz', 'rt'):  # root level n mind maxd（out/roots_b10/a*.log を詰めたもの）
    a, L, n, lo, hi = map(int, l.split())
    logs.setdefault(a, []).append((L, n, lo, hi))
big = levels(O + 'big_root_a1000381.log')


def mean_D(roots):
    num = np.zeros(NMAX + 1); den = np.zeros(NMAX + 1)
    num[0] = sum(len(str(a)) for a in roots); den[0] = len(roots)
    for a in roots:
        lv = logs[a] if a != 1000381 else big
        for L, n, lo, hi in lv:
            if n and L <= NMAX:
                num[L] += n * (lo + hi) / 2; den[L] += n
    D = np.zeros(NMAX + 1)
    last = 0
    for j in range(NMAX + 1):
        if den[j] > 0 and (j == 0 or last == j - 1):
            D[j] = num[j] / den[j]; last = j
        else:
            D[j] = D[j - 1] + math.log10(D[j - 1]) + math.log10(4.5)
    return D, last


def pred(D, kap, kinds, ntree, hs, kersting):
    m = 1 + kap / (D * math.log(10))
    c = (S2 + m * m - m) / (2 * m * m) if kersting else np.full_like(m, S2 / 2)
    r = []
    for h in hs:
        pt = {}
        for t in (0, 1, 2):
            if h <= t:
                pt[t] = 1.0; continue
            mu = np.concatenate([[1.0], np.cumprod(m[t:h])])
            pt[t] = min(1.0, 1 / (1 / mu[-1] + np.sum(c[t:h] / mu[:-1])))
        r.append(sum(k * (1 - math.prod(1 - pt[t] for t in ts)) for ts, k in kinds.items()) / ntree)
    return r


def setup(sel):
    ts = [(a, H, f) for a, H, f in trees if f and sel(a)]
    kinds = Counter(tuple(sorted(f)) for _, _, f in ts)
    Hs = np.array([H for _, H, _ in ts])
    return ts, kinds, Hs, [float(np.mean(Hs >= h)) for h in TAB]


def fit(D, kinds, n, ob, kersting):
    best = None
    for k in KAPS:
        pr = pred(D, k, kinds, n, TAB, kersting)
        sse = sum(math.log(a / b) ** 2 for a, b in zip(pr, ob))
        if best is None or sse < best[1]:
            best = (k, sse)
    return best


allD, last = mean_D([a for a, _, _ in trees])
import os
if os.path.exists(O + 'D_roots10.npy'):  # 原稿 v2 の D_j（手元だけ）との照合
  ref = np.load(O + 'D_roots10.npy')
  print('D check vs D_roots10.npy (depths 0..800): max abs diff', float(np.max(np.abs(allD[:801] - ref[:801]))), 'measured to depth', last)
ts, kinds, Hs, ob = setup(lambda a: True)
print('trees', len(ts), 'observed', [round(x, 4) for x in ob])
for kersting in (False, True):
    nm = 'Kersting c_k' if kersting else 'sigma^2/2'
    for k in (0, 0.7, 1, 2):
        print(f'{nm:13s} kappa={k}: pred/obs', [round(a / b, 2) for a, b in zip(pred(allD, k, kinds, len(ts), TAB, kersting), ob)])
    sc = []
    for k in (0, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.5, 2.0):
        pr = pred(allD, k, kinds, len(ts), TAB, kersting)
        sc.append(f'{k}:{sum(math.log(a / b) ** 2 for a, b in zip(pr, ob)):.3f}')
    print(f'{nm:13s} SSE', ' '.join(sc), ' best', fit(allD, kinds, len(ts), ob, kersting))

for k in (0, 0.7, 1, 2):
    a = pred(allD, k, kinds, len(ts), TAB, False); b = pred(allD, k, kinds, len(ts), TAB, True)
    print(f'kappa={k}: largest change of pred/obs between sigma^2/2 and c_k', round(max(abs(x - y) / o for x, y, o in zip(a, b, ob)), 4))
m1 = 1 + 0.7 / (allD[1] * math.log(10)); print('c_1 at kappa=0.7:', round((S2 + m1 * m1 - m1) / (2 * m1 * m1), 5), 'D_1 =', round(allD[1], 2))
splits = [('lower half', lambda a: a < 1001500), ('upper half', lambda a: a >= 1001500),
          ('even', lambda a: a % 2 == 0), ('odd', lambda a: a % 2 == 1)]
for kersting in (False, True):
    for (nm, tr), (nm2, te) in zip(splits, [splits[1], splits[0], splits[3], splits[2]]):
        trs, kd, _, obt = setup(tr)
        for Dsrc in ('all', 'train'):
            D = allD if Dsrc == 'all' else mean_D([a for a, _, _ in trs])[0]
            k, _ = fit(D, kd, len(trs), obt, kersting)
            tes, kd2, _, obe = setup(te)
            pr = pred(D, k, kd2, len(tes), TAB, kersting)
            rat = [a / b for a, b in zip(pr, obe)]
            print(f"{'Kersting' if kersting else 'sigma2/2'} train={nm:10s} D={Dsrc:5s} kappa={k} test pred/obs {min(rat):.2f}..{max(rat):.2f} max rel err {max(abs(x - 1) for x in rat):.2f}  ", [round(x, 2) for x in rat])
