"""6本の帰着（(T_013)・(T_014) 無し）の独立な確かめ。pack.hpp と別の書き方で、
(1) dp_reduction/brute_sets.py の packing（定義どおり）で S ⊂ {0..n−1} を全部、(2) 長い無作為の S、(3) dp_closure.py の写しの閉包。
(4) 値を1下げた反例を packing で確かめる。"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "dp_reduction"))
from brute_sets import packing, scan
from dp_closure import closure
NO = -10**6
V = dict(s=3, b1=10, b2=8, b3=6, b4=6, c=15, t013=NO, t014=NO)
def cl(V): return closure(c3=V["c"], t013=V["t013"], t014=V["t014"], b=(V["b1"], V["b2"], V["b3"], V["b4"]), s=V["s"])
print("閉包（Python）", cl(V)); n = 16
print("S ⊂ {0..%d} 全部: 最小の余りと例" % (n - 1), scan(n, V))
random.seed(7); worst = 99
for _ in range(6000):
    L = random.randint(17, 90); p = random.choice([.3, .45, .6, .75, .9, .97])
    S = [i for i in range(L) if random.random() < p] or [0]; worst = min(worst, packing(frozenset(S), V) - 2 * len(S))
print("無作為 6000 個の最小の余り", worst)
for k in ("s", "b1", "b2", "b3", "b4", "c"):
    W = dict(V); W[k] -= 1; print(k, "を1下げた閉包", cl(W))
