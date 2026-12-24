"""A2 の残り二つ: W₂ の二窓 + d の二窓に、W′ の下りの A 要求を一つずつ足す（並べ方 6! に抑える）。
引数: W′ の形 と 足す要求の番号。"""
import sys, time
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS
wvs, i = sys.argv[1], int(sys.argv[2])
wv = next(w for w in WVS if ''.join(w) == wvs); path = next(p for p in PATHS if ''.join(p) == '-+++---')
q2, q3, wd = analyse_core(wv, path); qb, qa = dwin(wv, path)
wreq = [(j, S) for (y, j, S, inner) in wd if not inner]
t0 = time.time()
v = solve([q2, q3, qb, qa, wreq[i]], before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
k = len(wd); pu = PATH_UNITS[''.join(path)]
print('W′', wvs, '足した要求', wreq[i], 'ILP', v, '全部A', None if v is None else v + k + pu, '要る 13', f'{time.time()-t0:.0f}s', flush=True)
