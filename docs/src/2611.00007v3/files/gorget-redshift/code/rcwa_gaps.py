"""箱形の模型（table2_model.stack）のメラノソームの層（殻 'm' と空気の層 'a'）を、幅 W の板がすき間を空けて横に並ぶ形にする。
すき間はケラチンで埋め、上下の層ですき間の位置はそろえる（いちばん単純な置き方）。垂直入射、TE と TM の平均、RCWA（grcwa）。
周期 W は波長より長いので回折が出る。反射は 0 次（鏡の向き）だけを数える。"""
import math, sys, numpy as np, grcwa
import table2_model as m
from residual_map import EMP
from joint_search import lobe, lams
P = ('gorget', 'crown', 'tail'); HI = {'gorget': 1000}; NX = 100; NG = 21   # 41・200 と 500〜700nm で 0.0001 以内（rcwa_gaps の検算、11/17）
LAMS = lams[::2]
def R0(L, lam, W, gap, pol):
    nk, nm = m.n_ker(lam), m.n_mel(lam)
    obj = grcwa.obj(NG, [W + 0.37, 0], [0, 1.0], 1/lam, 0.0, 0.0, verbose=0)
    obj.Add_LayerUniform(0, 1.0); grids = []; ng = int(round(gap*NX))
    for kind, d, fa in L:
        if d <= 0: continue
        if kind == 'k':
            obj.Add_LayerUniform(d, np.conj(nk**2)); continue
        n = nm if kind == 'm' else fa*1 + (1-fa)*nm
        obj.Add_LayerGrid(d, NX, 1); g = np.full((NX, 1), np.conj(n**2)); g[:ng, 0] = np.conj(nk**2); grids.append(g)
    obj.Add_LayerUniform(0, np.conj(nk**2)); obj.Init_Setup()
    obj.GridLayer_geteps(np.concatenate([g.flatten() for g in grids]))
    obj.MakeExcitationPlanewave(1 if pol == 'p' else 0, 0, 0 if pol == 'p' else 1, 0, order=0)
    Ri = obj.RT_Solve(normalize=1, byorder=1)[0]
    return float(np.real(Ri[0]))
def metric(sp, spec):
    q = {}
    for p in P:
        c, o = lobe(np.interp(lams, LAMS, spec[p]), hi=HI.get(p, 800)); q[p] = c/EMP[(sp, p)]
    return q['gorget']/math.sqrt(q['crown']*q['tail']), q
for sp in (sys.argv[1:] or ('branickii', 'hybrid', 'gularis')):
    Ls = {p: m.stack(*m.T2[(sp, p)]) for p in P}
    g1, _ = metric(sp, {p: m.refl(LAMS, Ls[p]) for p in P})
    out = [f'1次元 {g1:.3f}']
    for gap in (0.05, 0.10):
        spec = {p: np.array([0.5*(R0(Ls[p], l, 1000, gap, 's') + R0(Ls[p], l, 1000, gap, 'p')) for l in LAMS]) for p in P}
        g, q = metric(sp, spec)
        out.append(f'すき間{gap:.0%} {g:.3f}（喉/頭頂/尾 {q["gorget"]:.3f}/{q["crown"]:.3f}/{q["tail"]:.3f}）')
    print(f'{sp:9s} ' + '  '.join(out), flush=True)
