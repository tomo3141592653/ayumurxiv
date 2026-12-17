"""A2 型の (C) Case B: d の二窓 + d′ の A の要求（x+1 ∈ T₁ なので必須）+ 芯の下り（g、h₀、W′ の下り）ごとに A（要求）か無払い（+3）。
s₂ の要求は入れない（入れない方が弱い）。要求は 4 本までの部分集合で解く（減らすのは緩和）。合計 = ILP + W′ の下り k + 3·無払い。要るのは 16。"""
import itertools, time
import ladder_ilp
from ladder_ilp import solve
from a2_ilp2 import kw
from a2_ilp3 import dwin
from a2_ilp7 import dprime_req
from a2_coredowns import core_downs
from a2_anneal import WVS, PATHS
from a2_ilp2 import SP
cache = {}
def ilp(reqs):
    key = tuple(sorted(reqs))
    if key not in cache:
        idx_b = [i for i, r in enumerate(reqs) if r in (BQ, AQ)]
        v = solve(list(reqs), before=tuple((i, ('B', 0)) for i in idx_b), **kw)[0]
        cache[key] = 99 if v is None else v
    return cache[key]
for wv in WVS:
    path = PATHS[0]
    BQ, AQ = dwin(wv, path); dq = dprime_req(wv, path)
    cds = core_downs(wv, path)                    # (時刻, 高さ, 要求 or None)
    k = sum(1 for t in range(SP, SP + len(wv)) if ''.join(core_downs.__module__) and False) or len([1 for (e, y, r) in cds if e >= SP])
    best = None; t0 = time.time()
    free = [(e, y, r) for (e, y, r) in cds if r is not None]
    for ch in itertools.product('AU', repeat=len(free)):
        nU = ch.count('U')
        pool = [BQ, AQ] + ([dq] if dq else []) + [r for (e, y, r), c in zip(free, ch) if c == 'A']
        v = 0
        for size in range(1, min(4, len(pool)) + 1):
            for sub in itertools.combinations(pool, size):
                v = max(v, ilp(sub))
        tot = v + k + 3 * nU
        if best is None or tot < best[0]: best = (tot, ch, v)
    print('W′', ''.join(wv), '芯の下り', cds, 'd′', dq, '最小', best, '要る 16', '打ち切り', len(ladder_ilp.STOPS), f'{time.time()-t0:.0f}s', flush=True)
