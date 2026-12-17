"""A2 の残り二つ: W₂ の二窓 + d の二窓 + W′ の下りの A 要求を全部（並べ方 7! = 5040）。引数: W′ の形。"""
import sys, time
import ladder_ilp
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS
wvs = sys.argv[1]
wv = next(w for w in WVS if ''.join(w) == wvs); path = next(p for p in PATHS if ''.join(p) == '-+++---')
q2, q3, wd = analyse_core(wv, path); qb, qa = dwin(wv, path)
wreq = [(j, S) for (y, j, S, inner) in wd if not inner]
t0 = time.time()
v = solve([q2, q3, qb, qa] + wreq, before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
k = len(wd); pu = PATH_UNITS[''.join(path)]
print('W′', wvs, 'W′ の要求', wreq, 'ILP', v, '全部A', None if v is None else v + k + pu, '要る 13', '打ち切り', len(ladder_ilp.STOPS), f'{time.time()-t0:.0f}s', flush=True)
