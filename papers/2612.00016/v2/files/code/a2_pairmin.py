"""A2 の残り二つ: w₃（e₁ の証人、x−3）が w₂（e₀ の証人、x−2）より前のとき、その間の単位を K 以上と仮に置くと、ILP がいくつになるか。"""
import sys
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS
for wvs in ('--++', '-+-+'):
    wv = next(w for w in WVS if ''.join(w) == wvs); path = next(p for p in PATHS if ''.join(p) == '-+++---')
    q2, q3, wd = analyse_core(wv, path); qb, qa = dwin(wv, path)
    k = len(wd)
    for K in range(0, 7):
        v, o = solve([q2, q3, qb, qa], before=((2, ('B', 0)), (3, ('B', 0))), pairmin=(1, 0, K), **kw)
        print('W′', wvs, 'K', K, 'ILP', v, '全部A', v + k, '並び', o, flush=True)
