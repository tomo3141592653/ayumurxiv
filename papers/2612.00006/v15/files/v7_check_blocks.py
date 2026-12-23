"""区間ごとの組み替えの証明書（JSON: t → 重みの分子の列、分母 2^45。ChatGPT 形式は先頭に 0、自分の v7_blocks.json は先頭なし）を、
自分の基礎重み（v2_phal_base_3000.npz）で整数のまま確かめる。読むだけで、証明書の側のコードは使わない。
条件 Σ_{d|j≤k} y_j ≥ 2^45/d、G_t > 0、係数の下界 Σ G_t·(2 artanh(1/(2t+1)) の最初の8項)、
明示版の小さい a の損失 a Σ_t (1.001/t + 1e-9) max(0, Σ_{a|j}(u_j − y_j)) の最大（ChatGPT ノート §5 は 1/4 未満が要る）。
使い方: python -I v7_check_blocks.py <このフォルダ> blocks.json
# no-test: 検算用
"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
here = sys.argv[1]; data = json.load(open(sys.argv[2]))
m = np.load(here + '/v2_phal_base_3000.npz')['m']; DW = 3 << 20; H = 1 << 45
def beta4(x):
    for i, q in enumerate((2, 3, 5, 7)):
        if x % q == 0: return i
    return 4
coef = Fr(0); rows = 0; cost = {}
for key, y in data.items():
    t = int(key); k = t // 2
    if len(y) == k + 1: assert y[0] == 0; y = y[1:]
    assert len(y) == k and all(isinstance(v, int) and v >= 0 for v in y) and 10 <= t
    u = [Fr(int(m[beta4(j) if j > 1 else 4][t // j]), DW * j) for j in range(1, k + 1)]
    for d in range(1, k + 1):
        assert d * sum(y[d - 1::d]) >= H, (t, d); rows += 1
    G = sum(u) - Fr(sum(y), H); assert G > 0, t
    z = Fr(1, 2 * t + 1); coef += G * sum(2 * z**i / i for i in range(1, 16, 2))   # log(1+1/t) = 2 artanh(1/(2t+1)) ≥ 最初の8項
    for a in range(2, k + 1):
        dl = sum(u[j - 1] for j in range(a, k + 1, a)) - Fr(sum(y[a - 1::a]), H)
        if dl > 0: cost[a] = cost.get(a, 0) + a * dl * (Fr(1001, 1000 * t) + Fr(1, 10**9))
print('intervals', len(data), 'rows', rows, 'max t', max(map(int, data)))
print('coefficient >=', float(coef), ' (exact lower bound, 12 digits:', f'{float(coef):.12f})')
a, c = max(cost.items(), key=lambda kv: kv[1]); print('max explicit loss coefficient', float(c), 'at a =', a)
