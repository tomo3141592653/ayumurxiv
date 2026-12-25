"""A2 の残り二つ（W′ --++ / -+-+、道 -+++---）に W′ の下りの A 要求も足す。
全部 A の枝で: W₂ の二窓（等号）+ d の二窓 + W′ の内側に証人のない下りの A 要求。"""
import sys, time
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS

targets = [(wv, p) for wv in WVS for p in PATHS] if 'all' in sys.argv else \
          [(wv, p) for wv in WVS for p in PATHS if ''.join(wv) in ('--++', '-+-+') and ''.join(p) == '-+++---']
for wv, path in targets:
    q2, q3, wd = analyse_core(wv, path)
    qb, qa = dwin(wv, path)
    wreq = [(j, S) for (y, j, S, inner) in wd if not inner]
    k = len(wd); pu = PATH_UNITS[''.join(path)]
    t0 = time.time()
    v = solve([q2, q3, qb, qa] + wreq, before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
    print('W′', ''.join(wv), '道', ''.join(path), 'W′ の要求', wreq, 'ILP', v, '全部A', None if v is None else v + k + pu,
          '要る 13', f'{time.time()-t0:.0f}s', flush=True)
