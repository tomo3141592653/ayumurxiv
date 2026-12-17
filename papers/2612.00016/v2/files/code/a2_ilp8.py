"""A2 の残り二つ: 基本の 4 本（W₂ の二窓 + d の二窓）に、芯の下り（g、h₀、W′ の下り）と d′ の A の要求から一本を足す。
どの部分集合の値も下界（要求を減らすのは緩和）。引数: W′ の形、足す要求 j S。"""
import sys, time
import ladder_ilp
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS
wvs = sys.argv[1]; extra = [(int(sys.argv[i]), int(sys.argv[i + 1])) for i in range(2, len(sys.argv), 2)]
wv = next(w for w in WVS if ''.join(w) == wvs); path = next(p for p in PATHS if ''.join(p) == '-+++---')
q2, q3, wd = analyse_core(wv, path); qb, qa = dwin(wv, path)
t0 = time.time()
v = solve([q2, q3, qb, qa] + extra, before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
k = len(wd)
print('W′', wvs, '足した要求', extra, 'ILP', v, '全部A', None if v is None else v + k, '要る 13', '打ち切りの数', len(ladder_ilp.STOPS), f'{time.time()-t0:.0f}s', flush=True)
