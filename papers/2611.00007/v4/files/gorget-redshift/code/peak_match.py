"""山の対応づけの確かめ（11/30、窓の確認の続き）: 模型の山を「窓の中の最大」ではなく
「最大の h 倍以上の高さの極大のうち、実測の山にいちばん近いもの」に替えて、誤差なしの最小を出し直す。
頭頂の計算に高さ 0.9 倍前後の2番目の山がある（branickii・gularis）ので、最大を取ると実測と違う次数の山を比べている可能性がある。
    EMP_SOURCE=dryad_ref python peak_match.py 0.5
"""
import io, contextlib, os, sys, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import unify_window as U
import table2_model as m
H = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5

def spectrum(sp, gi, pi):
    g = U.GRID[gi][1]; v = m.T2[(sp, U.P[pi])]
    L = U.t2_layers(v, 1.0, *g[1:]) if g[0] == 't2' else U.ty_layers(v, 1.0, *g[1:])
    return U.R_of(L)

def base_spectrum(sp, pi):
    L = m.stack(*m.T2[(sp, U.P[pi])])
    return U.R_of([(U.nk if kd == 'k' else (U.nm0 if kd == 'm' else f + (1-f)*U.nm0), th) for kd, th, f in L])

def peak(R, pi, target):
    sel = (U.lams >= 400) & (U.lams <= U.HI[pi]); x = U.lams[sel]; y = R[sel]
    top = y.max()
    jmax = int(np.argmax(y))
    # 窓の端の点は山として数えない（最大がたまたま端にあるときだけ残す）
    loc = [j for j in range(1, len(y)-1) if y[j] >= y[j-1] and y[j] >= y[j+1] and y[j] >= H*top] + [jmax]
    jnear = min(loc, key=lambda j: abs(x[j]-target))
    return x[jmax], x[jnear]

print(f'実測 {os.environ.get("EMP_SOURCE")}、極大の高さの下限 {H} 倍')
for sp in U.SP:
    emp = U.EMP[sp][:, 0]
    base = np.array([peak(base_spectrum(sp, pi), pi, emp[pi]) for pi in range(3)])  # 部位 × (最大, 近い)
    tab = np.array([[peak(spectrum(sp, gi, pi), pi, emp[pi]) for pi in range(3)] for gi in range(len(U.GRID))])  # 格子 × 部位 × (最大, 近い)
    for k, lab in ((0, '最大の山'), (1, '実測に近い山')):
        q = tab[:, :, k]/emp[None, :]; b = base[:, k]/emp
        c = q[:, 0]/q[:, 1]; okc = np.abs(q[:, 1]-1) <= 0.20
        g = q[:, 0]/np.sqrt(q[:, 1]*q[:, 2]); okg = okc & (np.abs(q[:, 2]-1) <= 0.20)
        gs = '保留' if emp[2] >= 695 else (f'{g[okg].min():.3f}' if okg.any() else '採用なし')
        cs = f'{c[okc].min():.3f}' if okc.any() else '採用なし'
        sw = int((tab[:, :, 0] != tab[:, :, 1]).any(axis=1).sum())
        print(f'{sp:9s} {lab}: 補正なし 頭頂と尾 {b[0]/np.sqrt(b[1]*b[2]):.3f}・頭頂だけ {b[0]/b[1]:.3f} | 最小 頭頂と尾 {gs}・頭頂だけ {cs}'
              + (f' | 山が入れ替わる格子点 {sw}/{len(U.GRID)}' if k else ''), flush=True)
    print(f'{"":9s} 実測の山 {emp.round(0)}  補正なしの模型 最大 {base[:,0]} 近い {base[:,1]}', flush=True)
