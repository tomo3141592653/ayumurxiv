"""joint_search_types.py の続き: 対照の部位（頭頂・尾）の模型÷実測が 1±tol に入る設定だけで最小を取る。
比だけ下げて対照部位の合いを崩した設定（型I 雑種で尾 1.50 など）を外すため。"""
import itertools, math, numpy as np
import table2_model as m
from residual_map import EMP
from joint_search import lobe
from joint_search_types import refl, stack, TYPES, P, HI, DN, CS, PT, n600
res = {}
for t, frac in TYPES.items():
    for sp in ('branickii', 'hybrid', 'gularis'):
        rows = []
        for dn, cs, pt in itertools.product(DN, CS, PT):
            q = {}; ok = True
            for p in P:
                air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
                D = 2*mel + air
                c, o = lobe(refl(stack(air, cs*cor, ker, lay, mel, D + pt*(ptt - D)), frac, dn), hi=HI.get(p, 800))
                q[p] = c/EMP[(sp, p)]; ok &= o
            rows.append((q['gorget']/math.sqrt(q['crown']*q['tail']), q))
        out = []
        for tol in (0.10, 0.15, 0.20, 9):
            ok = [r for r in rows if abs(r[1]['crown']-1) <= tol and abs(r[1]['tail']-1) <= tol]
            out.append(f'{"制約なし" if tol == 9 else f"±{tol:.0%}"} {min(r[0] for r in ok):.3f}({len(ok)})' if ok else f'±{tol:.0%} 該当なし')
        print(f'型{t:3s} {sp:9s} ' + '  '.join(out), flush=True)
