"""査読（--note 2回目、11/18）の分析の指摘2つへの対応。
(1) 実測と模型を同じ波長区間 420〜700nm・同じ手順で比べる。指標は二つを別々に出す:
    P = 区間内の最高点、W = 区間内の重心（最高点の両側で半分の高さまで、区間の端で切れたら端まで。read_fig4_centroid.py の実測と同じ手順）。
    区間外を含む本当の重心は判定しない。
(2) 誤差の標本ごとに補正の探索をやり直し、対照部位（頭頂・尾の模型÷実測が 1±tol）もその都度判定する。
探索範囲は前と同じ: 表2の模型（joint_search.py の dn×fa×皮層×上の板 225点）＋ 体積分率の型 I〜III（joint_search_types.py の dn×皮層×上の板 各45点）。
誤差: 実測の読み取り σ=7nm（部位ごと独立、正規分布）。寸法の誤差（相対 5%、部位間の相関 ρ）は --dims で別に回す（重いので試行数は少ない）。
"""
import io, contextlib, itertools, math, sys, os as _os, numpy as np
import table2_model as m
with contextlib.redirect_stdout(io.StringIO()):
    import read_fig4_centroid as C
from joint_search_types import TYPES, stack as tstack
lams = np.arange(300, 1301, 2.0)
WIN = (lams >= 420) & (lams <= 700); HI = {0: 1000, 1: 800, 2: 800}  # 主な山を探す上端（喉は 1000、joint_search.py と同じ）
SP = ('branickii', 'hybrid', 'gularis'); P = ('gorget', 'crown', 'tail')
n_orig = m.n_mel; nk = m.n_ker(lams); nm0 = n_orig(lams); n600 = n_orig(600.0).real

def R_of(layers):
    """layers: [(n の配列, 厚さ)]。基板はケラチン（table2_model.refl と同じ式を波長方向にまとめた）"""
    a = np.ones_like(lams, complex); b = np.zeros_like(a); c = np.zeros_like(a); d = np.ones_like(a)
    for n, th in layers:
        dl = 2*np.pi*n*th/lams; cs, sn = np.cos(dl), np.sin(dl)
        e, f, g, h = cs, 1j*sn/n, 1j*n*sn, cs
        a, b, c, d = a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h
    B = a + b*nk; Cc = c + d*nk
    return np.abs((B - Cc)/(B + Cc))**2

def defs(R, pi=1):
    """(P, W)。P = 主な山（400〜HI の最大）の最高点、切らない。W = 主な山の周りの半値の重心を 420〜700nm で切って取る。
    主な山が 700nm より外: 喉なら W は区間の端で切った値（喉の模型を短めに見積もる＝線の下に出やすい側）、頭頂・尾なら比べられないので nan。"""
    sel = (lams >= 400) & (lams <= HI[pi]); i = int(np.flatnonzero(sel)[np.argmax(R[sel])])
    Pv = lams[i]
    wi = np.flatnonzero(WIN); lo, hi = wi[0], wi[-1]
    if i > hi:
        if pi != 0: return Pv, np.nan
        i = hi
    h = R[i]/2; a = b = i
    while a > lo and R[a-1] > h: a -= 1
    while b < hi and R[b+1] > h: b += 1
    w = R[a:b+1]; return Pv, float((lams[a:b+1]*w).sum()/w.sum())

def _scale(v, s):
    """s が数なら層の数以外を一律に、長さ 6 の配列なら特徴ごとに掛ける（層の数の欄は使わない）"""
    f = np.broadcast_to(np.asarray(s, float), (6,)) if np.ndim(s) else np.full(6, float(s))
    return [x*f[i] if i != 3 else x for i, x in enumerate(v)]

def t2_layers(v, s, dn, fa, cs, pt):
    air, cor, ker, lay, mel, ptt = _scale(v, s)
    top = (2*mel + air) + pt*(ptt - (2*mel + air))
    nm = nm0 + dn; out = []
    for kind, th, f in m.stack(air, max(cs*cor, 0.001), ker, lay, mel, top, fa=fa, fa_top=fa):
        out.append((nk if kind == 'k' else (nm if kind == 'm' else f + (1-f)*nm), th))
    return out

def ty_layers(v, s, frac, dn, cs, pt):
    air, cor, ker, lay, mel, ptt = _scale(v, s)
    D = 2*mel + air; fk, fm, fa = frac; nm = nm0 + dn
    return [(nk if kind == 'k' else fk*nk + fm*nm + fa, th) for kind, th in tstack(air, cs*cor, ker, lay, mel, D + pt*(ptt - D))]

DN = np.linspace(1.55 - n600, 1.75 - n600, 5); FA = np.linspace(0.6, 1.0, 5); CS = (0.0, 0.5, 1.0); PT = (0.0, 0.5, 1.0)
GRID = [('表2', ('t2', dn, fa, cs, pt)) for dn, fa, cs, pt in itertools.product(DN, FA, CS, PT)] + \
       [(f'型{t}', ('ty', TYPES[t], dn, cs, pt)) for t in TYPES for dn, cs, pt in itertools.product(DN, CS, PT)]

def model_table(sp, scale=None):
    """格子の各点 × 部位 の (P, W)。scale は部位ごとの寸法の倍率"""
    out = np.zeros((len(GRID), 3, 2))
    for gi, (_, g) in enumerate(GRID):
        for pi, p in enumerate(P):
            s = 1.0 if scale is None else scale[pi]
            v = m.T2[(sp, p)]
            L = t2_layers(v, s, *g[1:]) if g[0] == 't2' else ty_layers(v, s, *g[1:])
            out[gi, pi] = defs(R_of(L), pi)
    return out

EMP = {sp: np.array([[C.res[(sp, p)][0], C.res[(sp, p)][1]] for p in P]) for sp in SP}  # 部位 × (P, W)
if _os.environ.get('EMP_SOURCE') in ('dryad_ref', 'dryad_mean'):
    # 2026-11-24: 実測を、図4の画素読みから Dryad の SI_color_dataset.csv の数値に替える（dryad_emp.py、run_dryad_emp.py）
    import dryad_emp as _D
    _REF = {'branickii': 'FMNH_67693', 'hybrid': 'FMNH_511084', 'gularis': 'FMNH_286879'}
    if _os.environ['EMP_SOURCE'] == 'dryad_ref':
        EMP = {sp: np.array([_D.P_W(_D.SPEC[(sp, p, _REF[sp])]) for p in P]) for sp in SP}
    else:
        EMP = {sp: np.array([_D.P_W(np.mean([v for k, v in _D.SPEC.items() if k[0] == sp and k[1] == p], axis=0)) for p in P]) for sp in SP}

def best(mod, emp, k, tol):
    """mod: 格子×部位×定義、emp: 部位×定義。定義 k の指標の最小（対照部位 1±tol の点だけ）。該当なしは nan"""
    q = mod[:, :, k]/emp[None, :, k]
    g = q[:, 0]/np.sqrt(q[:, 1]*q[:, 2])
    ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol) & (np.abs(q[:, 2]-1) <= tol)
    if _os.environ.get('TAIL_EDGE') == 'skip' and k == 0 and emp[2, 0] >= 695:
        # 尾の最高点が観測区間の端（700nm）にある標本は、山の位置が未確定なので、喉÷頭頂だけで比と対照の制約を作る
        g = q[:, 0]/q[:, 1]
        ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol)
    if _os.environ.get('METRIC') == 'geo_strict' and emp[2, k] >= 695:
        return np.nan, None                                  # 尾の山が端にある標本は判定保留（頭頂単独に切り替えない）
    if _os.environ.get('METRIC') == 'crown':
        # 全個体に一貫した指標: 喉÷頭頂のみ（尾を使わない）
        g = q[:, 0]/q[:, 1]
        ok = np.isfinite(g) & (np.abs(q[:, 1]-1) <= tol)
    if not ok.any(): return np.nan, None
    i = int(np.flatnonzero(ok)[np.argmin(g[ok])]); return g[i], (i, q[i])

TOLS = (0.10, 0.15, 0.20, 9.0)
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'read'
    rng = np.random.default_rng(11)
    for sp in SP:
        mod = model_table(sp)
        for k, nmK in ((0, 'P 区間内の最高点'), (1, 'W 区間内の重心')):
            base_layers = [m.stack(*m.T2[(sp, p)]) for p in P]
            base = np.array([defs(R_of([(nk if kd == 'k' else (nm0 if kd == 'm' else f + (1-f)*nm0), th) for kd, th, f in L]), pi)[k] for pi, L in enumerate(base_layers)])
            qb = base/EMP[sp][:, k]; gb = qb[0]/math.sqrt(qb[1]*qb[2])
            line = f'{sp:9s} {nmK}: 実測 喉/頭頂/尾 {"/".join(f"{x:.0f}" for x in EMP[sp][:, k])}  補正なし {gb:.3f}（{"/".join(f"{x:.3f}" for x in qb)}）'
            for tol in TOLS:
                g, info = best(mod, EMP[sp], k, tol)
                lab = '制約なし' if tol > 1 else f'±{tol:.0%}'
                line += f'  {lab} ' + ('該当なし' if info is None else f'{g:.3f}[{GRID[info[0]][0]}; {"/".join(f"{x:.2f}" for x in info[1])}]')
            if k == 1: line += f'  （喉の主な山が700nmより外の点 {int((mod[:, 0, 0] > 700).sum())}/{len(GRID)}、頭頂・尾が外で除いた点 {int(np.isnan(mod[:, 1:, 1]).any(axis=1).sum())}）'
            print(line, flush=True)
            if mode == 'read':
                N = 4000
                for tol in (0.20, 9.0):
                    vals = []
                    for _ in range(N):
                        e = EMP[sp].copy(); e[:, k] = e[:, k] + rng.normal(0, 7, 3)
                        vals.append(best(mod, e, k, tol)[0])
                    v = np.array(vals); f = np.isfinite(v)
                    print(f'    読み取り σ=7nm・標本ごとに再探索 {"±20%" if tol < 1 else "制約なし"}: {N}試行中 線1.024以下 {int((v[f] <= 1.024).sum())}件'
                          f'（該当なし {int((~f).sum())}件） 最小の中央値 {np.median(v[f]):.3f} [{np.percentile(v[f], 2.5):.3f}, {np.percentile(v[f], 97.5):.3f}]', flush=True)
    if mode == 'dims':
        N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
        for sp in SP:
            for rho in (0.0, 1.0):
                cnt = {0: [], 1: []}
                for _ in range(N):
                    z = rng.normal(); sc = 1 + 0.05*(math.sqrt(rho)*z + math.sqrt(1-rho)*rng.normal(size=3))
                    mod = model_table(sp, sc)
                    for k in (0, 1):
                        e = EMP[sp].copy(); e[:, k] = e[:, k] + rng.normal(0, 7, 3)
                        cnt[k].append(best(mod, e, k, 0.20)[0])
                for k in (0, 1):
                    v = np.array(cnt[k]); f = np.isfinite(v)
                    print(f'{sp:9s} {"PW"[k]} 寸法5%(ρ={rho})+読み取り7nm・再探索・±20%: {N}試行中 線以下 {int((v[f] <= 1.024).sum())}件（該当なし {int((~f).sum())}） 中央値 {np.median(v[f]):.3f}', flush=True)
