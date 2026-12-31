"""v7 の補題 II′（素数の区間ごとの組み替え）の証明書を作って整数で確かめる（ChatGPT の添付ノート §3 の手順を自分で書いた）。
各 t（10 ≤ t ≤ TMAX）で k = ⌊t/2⌋、p..kp の新しい重み y_j/p を LP（min Σ y_j、Σ_{d|j≤k} y_j ≥ 1/d、y ≥ 0）で決め、
分母 2^45 に切り上げ、足りない条件があれば大きい d から順に y_d に足して直す。
古い重み u_j = W_{β4(j)}(⌊t/j⌋)/j（v2_phal_base_3000.npz、Phal の基礎重み。t > 7 なので素数の削りは無い。j ≥ 2 の最小素因数は P₁ 未満）。
G_t = Σ(u_j − y_j) > 0 の t だけ使う。係数の下界は Σ G_t·2x/(2+x)（x = 1/t、log(1+x) ≥ x − x²/2 + x³/3 − x⁴/4）を有理数で。
小さい a（2 ≤ a ≤ k、p の倍数でない）の被覆の損失の目安 a·Σ_t (1/t)·max(0, Σ_{a|j}(u_j − y_j))... ではなく、損失 = 新 − 旧 が負の分: a·Σ_t log(1+1/t)·max(0, Σ_{a|j}(u_j − y_j)) も出す。
出力: v7_blocks.json（t → 分子の列、分母 2^45）と要約。
使い方: python v7_cert.py TMAX
# no-test: 探索用
"""
import sys, json, math
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog

TMAX = int(sys.argv[1]); DEN = 1 << 45
d = np.load('v2_phal_base_3000.npz'); m = d['m']; DW = 3 << 20
def beta4(x):
    for i, q in enumerate((2, 3, 5, 7)):
        if x % q == 0: return i
    return 4
blocks = {}; coef = Fr(0); loss = {}
for t in range(10, TMAX + 1):
    k = t // 2
    u = [Fr(int(m[beta4(j) if j > 1 else 4][t // j]), DW * j) for j in range(1, k + 1)]
    A = np.zeros((k, k))
    for dd in range(1, k + 1): A[dd - 1, dd - 1::dd] = 1
    r = linprog(np.ones(k), A_ub=-A, b_ub=-1 / np.arange(1, k + 1), bounds=[(0, None)] * k, method='highs')
    y = [math.ceil(max(v, 0) * DEN) for v in r.x]
    for dd in range(k, 0, -1):   # 大きい d から直す（y_d を足すと d の約数の条件も助かる）
        s = sum(y[j - 1] for j in range(dd, k + 1, dd))
        need = -(-DEN // dd)      # ⌈DEN/d⌉: Σ y ≥ DEN/d を整数で
        if s * dd < DEN: y[dd - 1] += need - s
    for dd in range(1, k + 1):
        assert sum(y[j - 1] for j in range(dd, k + 1, dd)) * dd >= DEN, (t, dd)
    G = sum(u) - Fr(sum(y), DEN)
    if G <= 0: continue
    blocks[t] = y
    x = Fr(1, t); coef += G * (x - x**2 / 2 + x**3 / 3 - x**4 / 4)
    for a in range(2, k + 1):
        dl = sum(u[j - 1] - Fr(y[j - 1], DEN) for j in range(a, k + 1, a))
        if dl > 0: loss[a] = loss.get(a, 0) + a * float(dl) * math.log(1 + 1 / t)
    if t % 100 == 0: print(t, len(blocks), float(coef), flush=True)
json.dump({str(t): y for t, y in blocks.items()}, open('v7_blocks.json', 'w'))
print('intervals', len(blocks), 'max t', max(blocks), 'conditions', sum(t // 2 for t in blocks))
print('coefficient lower bound', float(coef), coef.limit_denominator(10**12))
worst = sorted(loss.items(), key=lambda kv: -kv[1])[:8]
print('largest a*sum log(1+1/t)*loss_a (times 1/log n is the loss in the covering condition of a):', [(a, round(v, 5)) for a, v in worst])
