"""喉と頭頂で型を変えたときの喉に固有の残差と、表2の寸法から出る空気の幾何学的な割合 air/(2*mel+air)。"""
import table2_model as m
from residual_map import EMP
import anatobird_style as A
for sp in ('branickii', 'hybrid', 'gularis'):
    for patch in ('gorget', 'crown'):
        air, cor, ker, lay, mel, ptt = m.T2[(sp, patch)]
        print(f'{sp:9s} {patch:6s} 空気の幾何学的な割合 {air/(2*mel+air):.2f}  メラノソーム層の割合（周期あたり） {(2*mel+air)/(2*mel+air+ker):.2f}')
for gt, ct in (('III','I'), ('III','II'), ('II','I')):
    out = []
    for sp in ('branickii', 'hybrid', 'gularis'):
        g = A.cen(A.refl(A.stack(*m.T2[(sp,'gorget')]), A.TYPES[gt]))[1]-EMP[(sp,'gorget')]
        k = A.cen(A.refl(A.stack(*m.T2[(sp,'crown')]), A.TYPES[ct]))[1]-EMP[(sp,'crown')]
        out.append(f'{g-k:+.0f}')
    print(f'喉 型{gt}・頭頂 型{ct}: 喉に固有の残差 ' + ' / '.join(out))
