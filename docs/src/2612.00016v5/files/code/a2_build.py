"""A2 の ILP 最適解（W′ -+-+、道 -+++---、並び w₃ → w₂ → d の A の証人 → d の B の証人 → d）を語に組み、
実際の払いを fast_inspect で数える。区間の中の並べ方は窓の和に効かないので一つ選ぶ。"""
import fast_inspect
from a2_anneal import core, WVS, PATHS, X
x = X
# 区間ごとの高さ（x からの差）の動き
k0 = '-----+-' + '+-+-' + '+' + '+-' + '+' * 3          # x−3 → x−2: 下り x−3:1, x−4:2?, …（下で数え直す）
def walk(start, s):
    h = start; hs = [h]
    for ch in s: h += 1 if ch == '+' else -1; hs.append(h)
    return hs
def downs(start, s):
    hs = walk(start, s); d = {}
    for i, ch in enumerate(s):
        if ch == '-': d[hs[i]] = d.get(hs[i], 0) + 1
    return {k: d[k] for k in sorted(d, reverse=True)}, hs[-1]
import sys
K0 = sys.argv[1] if len(sys.argv) > 1 else '----' + '-+' + '+-+-+' + '+-+' + '+' + '+-+' + '++'
K1 = sys.argv[2] if len(sys.argv) > 2 else '-----' + '-+' + '+' * 5
K2 = '--++++'                                               # x−2 → x: 下り x−2, x−3
for nm, st, s in (('k0', -3, K0), ('k1', -2, K1), ('k2', -2, K2)):
    print(nm, downs(st, s))
import os; wv = next(w for w in WVS if ''.join(w) == os.environ.get('WV', '-+-+')); path = next(p for p in PATHS if ''.join(p) == '-+++---')
C = core(wv, path, 0)
pre = '+' * (x - 3)
W = pre + K0 + K1 + K2[:-2]                                # a2_anneal の W は x−2 で終わる
w = W + ''.join(C) + os.environ.get('TAIL', '+-+-+-') + '+' * 15
u, P, cnt, kind, first, T1t, T2 = fast_inspect.analyse(w)
print('T₁ に x, x+1, x+2:', [h in T1t for h in (x, x + 1, x + 2)], ' Type II（x−7..x+2）:', [h - x for h in range(x - 7, x + 3) if h in T2])
d0, d1, d2 = T1t.get(x), T1t.get(x + 1), T1t.get(x + 2)
tau0 = first.get(x + 2) - 1; T1 = max(d1, tau0); t = d2 + 1
s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
print('d₀', d0, 'd₁', d1, 'd₂', d2, 'τ₀', tau0, 'T₁', T1, 's₂', s2)
print('W₂ の下りの払い', [(s, u[s] - x, cnt[s], kind[s]) for s in (s2, s2 + 1)])
band = [(i, u[i] - x, cnt[i], kind[i]) for i in range(len(w)) if w[i] == '-' and x - 5 <= u[i] <= x + 1]
val = sum((4 if c == 0 else (1 if c == 1 else 0)) for _, _, c, _ in band)
print('帯の単位の合計', val, ' T₁ 以前', sum((4 if c == 0 else (1 if c == 1 else 0)) for i, _, c, _ in band if i <= T1))
for i, h, c, k in band:
    if c != 1: print('  時刻', i, '高さ', h, '払い', c, k)
