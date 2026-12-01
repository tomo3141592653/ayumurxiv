"""throat_top_only.py の続き: 部位共通の補正の探索（unify_window の 360 点）に、喉だけの上の板の倍率 f を足す。
頭頂・尾の模型÷実測 ±20% の点だけで、区間内の最高点どうしの比の最小を出す。"""
import numpy as np
import unify_window as U
FS = (1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1)
res = {}
for sp in U.SP:
    line = f'{sp:9s}'
    for f in FS:
        s0 = np.ones(6); s0[5] = f
        mod = U.model_table(sp, [s0, 1.0, 1.0])
        # 実測の喉の山は 600〜648nm。模型の喉の山が 450nm 未満（比 0.75 未満）なのは、補正で山が動いたのではなく
        # 紫外側の別の次数の山の裾を拾っただけ（hybrid f=0.5 型I で確かめた: 主な山は 806nm、400nm 端に裾）。外す
        edge = mod[:, 0, 0] < 450; mod[edge, 0, 0] = np.nan
        g, info = U.best(mod, U.EMP[sp], 0, 0.20)
        res[(sp, f)] = g
        line += f'  f={f:.1f}: {g:.3f}（端{int(edge.sum())}点除外）' + ('' if info is None else f'[{U.GRID[info[0]][0]}]')
    print(line, flush=True)
for f in FS:
    n = sum(1 for sp in U.SP if np.isfinite(res[(sp, f)]) and res[(sp, f)] <= 1.024)
    print(f'f={f:.1f}: 線 1.024 以下の羽 {n}/3', flush=True)
