"""(B_4) の採点。払いの計算は b3/common.py の full をそのまま使う。
pairs4: x, x+4 ∈ T_1、x+1..x+3 ∉ T_1 の組ごとに (Σ_{x−5}^{x+3} c′, Q = T_2 ∩ [x−6, x+3] − x, x)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "b3"))
from common import *
HERE = os.path.dirname(os.path.abspath(__file__))
def pairs4(w, F=None):
    v, u, P, cn, kind, first, T1t, T2, c = F or full(w)
    return [(sum(c[h] - 2 * ((h - 1) in T2) for h in range(x - 5, x + 4)), frozenset(q - x for q in T2 if x - 6 <= q <= x + 3), x)
            for x in T1t if x + 4 in T1t and not any(x + i in T1t for i in (1, 2, 3))]
