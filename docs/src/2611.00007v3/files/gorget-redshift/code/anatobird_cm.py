"""メラニン濃度 Cm（Cm<1 で拡散した分布）を、型II のメラニンの分率 fm に掛け、減った分を空気に回す読み方で、
喉の Cm をいくつにすれば喉に固有の残差が消えるかを見る（頭頂は Cm=1）。Cm の正確な入れ方は補足に式が無いので、この読み方は仮定。"""
import table2_model as m
from residual_map import EMP
import anatobird_style as A
fk, fm, fa = A.TYPES['II']
for cm in (1.0, 0.8, 0.6, 0.4, 0.2):
    out = []
    for sp in ('branickii', 'hybrid', 'gularis'):
        g = A.cen(A.refl(A.stack(*m.T2[(sp,'gorget')]), (fk, fm*cm, fa+fm*(1-cm))))[1]-EMP[(sp,'gorget')]
        k = A.cen(A.refl(A.stack(*m.T2[(sp,'crown')]), A.TYPES['II']))[1]-EMP[(sp,'crown')]
        out.append(f'{g-k:+.0f}')
    print(f'喉の Cm={cm}: 喉に固有の残差 ' + ' / '.join(out), flush=True)
