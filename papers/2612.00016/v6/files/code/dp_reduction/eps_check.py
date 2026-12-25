"""値を1未満（ε）だけ下げても帰着が破れるかを、周期的な送り手の集合で確かめる。
各不等式について周期パターンを k 回くり返した S で、詰め込みの最大 M(S) − 2|S| を有理数で計算する。
k に比例して下がれば、どんな ε > 0 でも十分長い S で負になる。  # no-test: 探索用"""
import sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brute_sets import packing, BASE
PAT = {"b1": (14, [0, 3, 5, 7, 9, 10]), "b2": (2, [0]), "b3": (3, [0]), "b4": (7, [0, 4]), "c": (1, [0]),
       "t013": (14, [0, 3, 4, 5, 6, 7, 8, 9, 11]), "t014": (14, [0, 2, 3, 4, 5, 6, 7, 8, 11])}
eps = F(1, 100)
for name, (per, pat) in PAT.items():
    V = dict(BASE); V[name] = V[name] - eps
    best = None
    for k in range(1, 1501):
        S = frozenset(per * i + x for i in range(k) for x in pat)
        g = packing(S, V) - 2 * len(S)
        if g < 0:
            best = (k, len(S), packing(S, BASE) - 2 * len(S), g); break
    print(name, "を 1/100 下げる: 最初に負になるくり返し k, |S|, 元の値での余り, 下げた余り =", None if best is None else (best[0], best[1], str(best[2]), str(best[3])))
