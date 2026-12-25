"""箱形の模型（table2_model.stack、空気の層は空気とメラニンを fa=0.8 で線形に混ぜた1次元の層）の空気の層を、
横に周期 Λ で並ぶ「空気の箱（幅 fa·Λ）とメラニンの壁」の格子に置き換えて RCWA で解く。垂直入射、TE と TM の平均。周期は回折の次数がちょうど波長の格子点にかかって行列が特異になるのを避けるため 0.37nm ずらす。
他の層は一様のまま。主な指標（喉÷頭頂と尾の幾何平均）を1次元の値と比べる。"""
import math, sys, numpy as np, grcwa
import table2_model as m
from residual_map import EMP
from joint_search import lobe, lams
P = ('gorget', 'crown', 'tail'); HI = {'gorget': 1000}; NX = 60
def R_rcwa(L, lam, Lam, pol):
    nk, nm = m.n_ker(lam), m.n_mel(lam)
    obj = grcwa.obj(15, [Lam + 0.37, 0], [0, 1.0], 1/lam, 0.0, 0.0, verbose=0)
    obj.Add_LayerUniform(0, 1.0)
    grids = []
    for kind, d, fa in L:
        if kind == 'a' and d > 0:
            obj.Add_LayerGrid(d, NX, 1); g = np.full((NX, 1), np.conj(nm**2)); g[:int(round(fa*NX)), 0] = 1.0; grids.append(g)
        else:
            n = nk if kind == 'k' else (nm if kind == 'm' else 1.0)
            obj.Add_LayerUniform(max(d, 1e-3), np.conj(n**2))
    obj.Add_LayerUniform(0, np.conj(nk**2))
    obj.Init_Setup()
    if grids: obj.GridLayer_geteps(np.concatenate([g.flatten() for g in grids]))
    obj.MakeExcitationPlanewave(1 if pol == 'p' else 0, 0, 0 if pol == 'p' else 1, 0, order=0)
    R, T = obj.RT_Solve(normalize=1)
    return float(np.real(R))
def metric(spec):
    q = {}
    for p in P:
        c, o = lobe(spec[p], hi=HI.get(p, 800)); q[p] = c/EMP[(sp, p)]
    return q['gorget']/math.sqrt(q['crown']*q['tail']), q
for sp in (sys.argv[1:] or ('branickii', 'hybrid', 'gularis')):
    Ls = {p: m.stack(*m.T2[(sp, p)]) for p in P}
    g1, q1 = metric({p: m.refl(lams, Ls[p]) for p in P})
    out = [f'1次元 {g1:.3f}']
    for Lam in (100, 200, 300):
        spec = {p: np.array([0.5*(R_rcwa(Ls[p], l, Lam, 's') + R_rcwa(Ls[p], l, Lam, 'p')) for l in lams]) for p in P}
        g, q = metric(spec)
        out.append(f'Λ={Lam} {g:.3f}（喉/頭頂/尾 {q["gorget"]:.3f}/{q["crown"]:.3f}/{q["tail"]:.3f}）')
    print(f'{sp:9s} ' + '  '.join(out), flush=True)
