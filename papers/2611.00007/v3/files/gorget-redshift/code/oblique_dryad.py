"""3.6 の斜めの切片を、現行の指標と実測で計算し直す（2026-11-30。ratio_gm_orina.py は図4の画素読みの実測と重心の指標だった）。
層の寸法（層の数以外）を部位ごとに cosδ 倍して、補正なしの比を出す。δ は C. orina の値を借りる（喉 26°・頭頂 14°・尾 0° と 14°）。
指標は unify_window.py と同じ最高点 P。実測は選択した個体スペクトル（dryad_ref）と種の平均（dryad_mean）。
    python oblique_dryad.py
"""
import io, contextlib, math, os, numpy as np
import table2_model as m
import dryad_emp as D
with contextlib.redirect_stdout(io.StringIO()):
    import unify_window as U
REF = {'branickii': 'FMNH_67693', 'hybrid': 'FMNH_511084', 'gularis': 'FMNH_286879'}

def emp(sp, src):
    if src == 'ref': return np.array([D.P_W(D.SPEC[(sp, p, REF[sp])])[0] for p in U.P])
    return np.array([D.P_W(np.mean([v for k, v in D.SPEC.items() if k[0] == sp and k[1] == p], axis=0))[0] for p in U.P])

def model_peak(sp, pi, p, deg):
    s = math.cos(math.radians(deg)); air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
    L = m.stack(air*s, cor*s, ker*s, lay, mel*s, ptt*s)
    R = U.R_of([(U.nk if kd == 'k' else (U.nm0 if kd == 'm' else f + (1-f)*U.nm0), th) for kd, th, f in L])
    return U.defs(R, pi)[0]

for src in ('ref', 'mean'):
    for tail_deg in (None, 0, 14):
        deg = {'gorget': 26, 'crown': 14, 'tail': tail_deg or 0} if tail_deg is not None else {'gorget': 0, 'crown': 0, 'tail': 0}
        geo, crown = [], []
        for sp in U.SP:
            e = emp(sp, src)
            q = np.array([model_peak(sp, pi, p, deg[p]) for pi, p in enumerate(U.P)])/e
            geo.append('保留' if e[2] >= 695 else f'{q[0]/math.sqrt(q[1]*q[2]):.3f}'); crown.append(f'{q[0]/q[1]:.3f}')
        lab = '傾きなし' if tail_deg is None else f'喉26°・頭頂14°・尾{tail_deg}°'
        print(f'{src:4s} {lab:16s} 幾何平均 {" / ".join(geo)}   頭頂だけ {" / ".join(crown)}', flush=True)
