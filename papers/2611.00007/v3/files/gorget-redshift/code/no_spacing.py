"""Eliason 2020 の「板のあいだのケラチンを入れない模型」(no-spacing、本文 p.5・図S7/S8 で全部入りより少しよく合った)を、
Heliodoxa（Eliason 2023 表2）に当て、喉に固有の残差（喉の差−頭頂の差、重心）がどれだけ減るかを見る。
ker を 0 にする（板が接する）場合と、ker を半分にする場合。"""
import table2_model as m
from residual_map import EMP
from centroid_peak import both
def cen(L): return both(L)[1]
for lab, f in (('ker そのまま', 1.0), ('ker 半分', 0.5), ('ker 0（no-spacing）', 0.0)):
    out = []
    for sp in ('branickii', 'hybrid', 'gularis'):
        r = {}
        for patch in ('gorget', 'crown'):
            air, cor, ker, lay, mel, ptt = m.T2[(sp, patch)]
            r[patch] = cen(m.stack(air, cor, max(ker*f, 0.001), lay, mel, ptt)) - EMP[(sp, patch)]
        out.append(f"喉{r['gorget']:+.0f} 頭頂{r['crown']:+.0f} 固有{r['gorget']-r['crown']:+.0f}")
    print(f'{lab:18s} ' + ' | '.join(out), flush=True)
