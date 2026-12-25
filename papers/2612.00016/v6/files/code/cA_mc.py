"""(C) Case A (b) の (MC) の全部の枝: W′ の下り e₀, g, f（A か無払い）、e₁（A・無払い・B だけ）、e₁ が B だけなら g′（A (3,0) か無払い）。
W₂ の払い: 両方（要求 (2,23,'ge'), (3,42,'ge')、時刻 ≤ T₁ の目標 13）、e₀ だけ (2,23)、e₁ だけ (3,42)（目標 10）。
合計 = U(W′) + 無払いの g′ の +3 + ILP（s′ より前、lemB c2 = 2 は D₂(L₂) がありうる枝だけ）。目標に届かない枝を出す。
python3 cA_mc.py [順序 a|b]
"""
import sys, itertools
from multiprocessing import Pool
from ladder_ilp import solve

REQ = {'a': {'g': (3, 3), 'e0': (3, 6), 'e1': (4, 12), 'f': (5, 17)},
       'b': {'e0': (3, 3), 'g': (3, 6), 'e1': (4, 7), 'f': (5, 10)}}
W2 = {'両方': ([(2, 23, 'ge'), (3, 42, 'ge')], 13), 'e0': ([(2, 23, 'ge')], 10), 'e1': ([(3, 42, 'ge')], 10)}


def branches(o):
    R = REQ[o]
    for e0, g, f in itertools.product('AU', repeat=3):
        for e1 in 'AUB':
            for gp in ('AU' if e1 == 'B' else '-'):
                st = {'e0': e0, 'g': g, 'f': f, 'e1': e1}
                U = sum(4 if v == 'U' else 1 for v in st.values())
                reqs = [R[k] for k, v in st.items() if v == 'A']
                kw = dict(zero=(1,), fresh=True)
                if e1 == 'B':
                    kw = dict(zero=(1, 2), fresh=True, lastmin={1: 1})
                    if gp == 'A': reqs = reqs + [(3, 0)]
                    else: U += 3
                else:
                    kw['lemB'] = dict(c2=2, l3=True)
                yield (o, st, gp, U, reqs, kw)


def run(args):
    o, st, gp, U, reqs, kw, wname = args
    ex, need = W2[wname]
    if U >= need: return (o, st, gp, wname, U, 0, U - need)
    v, _ = solve(reqs + ex, H=5, **kw)
    tot = U + (v if v is not None else 99)
    return (o, st, gp, wname, U, v, tot - need)


if __name__ == '__main__':
    os_ = sys.argv[1:] or ['a', 'b']
    jobs = [b + (wn,) for o in os_ for b in branches(o) for wn in W2]
    with Pool(5) as p:
        res = p.map(run, jobs, chunksize=1)
    bad = [r for r in res if r[6] < 0]
    for r in sorted(res, key=lambda r: r[6])[:8]:
        print('順序', r[0], r[1], "g′", r[2], 'W₂', r[3], 'U(W′)', r[4], 'ILP', r[5], '余裕', r[6])
    print('枝', len(res), '届かない', len(bad))
