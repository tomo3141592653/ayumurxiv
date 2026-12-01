"""尾も入れて、部位ごとの 模型÷実測 を並べる。喉だけが外れるのか、頭頂が特別なのか。"""
import table2_model as m
from residual_map import EMP
from centroid_peak import both
def cen(L): return both(L)[1]
for sp in ('branickii', 'hybrid', 'gularis'):
    q = {}
    for p in ('gorget', 'crown', 'tail'):
        if (sp, p) in EMP: q[p] = cen(m.stack(*m.T2[(sp, p)]))/EMP[(sp, p)]
    print(sp, '  '.join(f'{p} {v:.3f}' for p, v in q.items()), ' 喉÷尾 %.3f' % (q['gorget']/q['tail']) if 'tail' in q else '', flush=True)
