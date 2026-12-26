"""θ1 = 9/4 の確かめと、そこに最低いる値。上限は S={0,2,4,6}（M ≤ 9）。"""
from below43 import closure, DATA, c_of
from fractions import Fraction as Fr
t = Fr(9, 4); print("データの最小, θ1 = 9/4:", closure(DATA, t), "c =", c_of(t), float(c_of(t)), flush=True)
print("θ1 = 16/7:", closure(DATA, Fr(16, 7)), flush=True)
W = dict(DATA)                       # 1つずつ、下げられるだけ下げて極小な組を1つ作る（T_014, T_013, b2L から先に）
for k in ("t014", "t013", "b2L", "c", "b1", "b4", "b3", "b2", "s"):
    lo, hi = 0, W[k]
    while lo < hi:
        m = (lo + hi) // 2; V = dict(W); V[k] = m
        if closure(V, t)[0] is True: hi = m
        else: lo = m + 1
    W[k] = lo
print("θ1 = 9/4 の極小な組の例:", W, closure(W, t), flush=True)
