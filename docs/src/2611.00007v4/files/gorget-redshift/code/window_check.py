"""査読10回目（11/30）の分析の指摘2: 補正で比が下がるのが、山が探す窓の外へ出たり別の山へ乗り換えたりしたせいではないかを確かめる。
誤差なしで、各指標の最小を与えた設定について、部位ごとに
  - 計算の山の位置と、窓の端（400 と上端）に張り付いていないか
  - 窓の中の2番目の極大の高さ（最大の何割か）と位置（山の取り違えの手がかり）
  - 補正なしの山からの移動
を出す。さらに頭頂・尾の窓の上端を 800→1000nm に広げて、最小と判定が変わるかを見る。
    EMP_SOURCE=dryad_ref python window_check.py
"""
import io, contextlib, os, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import unify_window as U
import table2_model as m

def spectrum(sp, gi, pi):
    g = U.GRID[gi][1]; v = m.T2[(sp, U.P[pi])]
    L = U.t2_layers(v, 1.0, *g[1:]) if g[0] == 't2' else U.ty_layers(v, 1.0, *g[1:])
    return U.R_of(L)

def base_peak(sp, pi):
    L = m.stack(*m.T2[(sp, U.P[pi])])
    return U.defs(U.R_of([(U.nk if kd == 'k' else (U.nm0 if kd == 'm' else f + (1-f)*U.nm0), th) for kd, th, f in L]), pi)[0]

def peaks_info(R, pi):
    sel = (U.lams >= 400) & (U.lams <= U.HI[pi]); x = U.lams[sel]; y = R[sel]
    i = int(np.argmax(y)); edge = i == 0 or i == len(y)-1
    loc = [j for j in range(1, len(y)-1) if y[j] >= y[j-1] and y[j] >= y[j+1] and j != i]
    sec = max(loc, key=lambda j: y[j]) if loc else None
    return x[i], edge, (x[sec], y[sec]/y[i]) if sec is not None else (None, 0.0)

def best_setting(mod, emp, kind, tol=0.20):
    q = mod[:, :, 0]/emp[None, :, 0]
    if kind == 'geo':
        if emp[2, 0] >= 695: return None, np.nan
        g = q[:, 0]/np.sqrt(q[:, 1]*q[:, 2]); ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol) & (np.abs(q[:, 2]-1) <= tol)
    else:
        g = q[:, 0]/q[:, 1]; ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol)
    if not ok.any(): return None, np.nan
    i = int(np.flatnonzero(ok)[np.argmin(g[ok])]); return i, g[i]

for hi_ct in (800, 1000):
    U.HI.update({1: hi_ct, 2: hi_ct})
    print(f'=== 頭頂・尾の窓 400〜{hi_ct}nm（喉 400〜{U.HI[0]}nm）, 実測 {os.environ.get("EMP_SOURCE")} ===', flush=True)
    for sp in U.SP:
        mod = U.model_table(sp); emp = U.EMP[sp]
        for kind, lab in (('geo', '頭頂と尾'), ('crown', '頭頂だけ')):
            gi, val = best_setting(mod, emp, kind)
            if gi is None:
                print(f'{sp:9s} {lab}: 判定保留または採用なし'); continue
            parts = []
            for pi, p in enumerate(U.P):
                pk, edge, (sx, sh) = peaks_info(spectrum(sp, gi, pi), pi)
                parts.append(f'{p} {pk:.0f}nm(補正なし {base_peak(sp, pi):.0f}){" 端" if edge else ""} 次の極大 {"-" if sx is None else f"{sx:.0f}nm {sh:.2f}"}')
            print(f'{sp:9s} {lab}: 最小 {val:.3f}{" ≤線" if val <= 1.024 else ""} 設定 {U.GRID[gi][0]} | ' + ' | '.join(parts), flush=True)
