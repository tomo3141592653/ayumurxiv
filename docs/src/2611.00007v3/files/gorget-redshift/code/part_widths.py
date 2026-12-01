"""部位ごとの山の半値全幅（FWHM）を、模型（補正なし）と実測（種の平均）で出す。主な山は 300〜1300nm の模型、実測は 300〜700nm。"""
import numpy as np
import unify_window as U
import dryad_emp as D
def fwhm(x, y):
    i = int(np.argmax(y)); h = y[i]/2
    l = i
    while l > 0 and y[l] > h: l -= 1
    r = i
    while r < len(y)-1 and y[r] > h: r += 1
    cutL, cutR = (l == 0 and y[0] > h), (r == len(y)-1 and y[-1] > h)
    return x[r]-x[l], x[i], cutL or cutR
for sp in U.SP:
    out = []
    for pi, p in enumerate(U.P):
        L = U.m.stack(*U.m.T2[(sp, p)])
        R = U.R_of([(U.nk if kd == 'k' else (U.nm0 if kd == 'm' else f+(1-f)*U.nm0), th) for kd, th, f in L])
        m = (U.lams >= 400) & (U.lams <= 900)
        wm, pm, cm = fwhm(U.lams[m], R[m])
        y = np.mean([v for k, v in D.SPEC.items() if k[0] == sp and k[1] == p], axis=0)
        e = (D.wl >= 400) & (D.wl <= 700)
        we, pe, ce = fwhm(D.wl[e], y[e])
        out.append(f'{p}: 模型 山{pm:.0f} 幅{wm:.0f}{"(端)" if cm else ""} / 実測 山{pe:.0f} 幅{we:.0f}{"(端)" if ce else ""}')
    print(sp, ' | '.join(out))
