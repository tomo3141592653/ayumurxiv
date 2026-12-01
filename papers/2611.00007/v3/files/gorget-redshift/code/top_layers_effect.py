"""皮層・最上段の板の扱いで、模型の主な山がどれだけ動くか（喉・頭頂）。
(1) そのまま (2) 皮層 0 (3) 最上段の板を通常の板と同じに (4) 皮層 0 かつ最上段も通常"""
import numpy as np, table2_model as m
lams = np.arange(400, 1001, 2.0)
def pk(L): R = m.refl(lams, L); return lams[np.argmax(R)]
for patch in ('gorget', 'crown'):
    for sp in ('branickii', 'hybrid', 'gularis'):
        air, cor, ker, lay, mel, ptt = m.T2[(sp, patch)]
        a = pk(m.stack(air, cor, ker, lay, mel, ptt))
        b = pk(m.stack(air, 0.001, ker, lay, mel, ptt))
        c = pk(m.stack(air, cor, ker, lay, mel, 2*mel+air))
        d = pk(m.stack(air, 0.001, ker, lay, mel, 2*mel+air))
        print(f'{sp:9s} {patch:6s} そのまま {a:.0f}  皮層なし {b:.0f}  最上段を通常に {c:.0f}  両方 {d:.0f}')
