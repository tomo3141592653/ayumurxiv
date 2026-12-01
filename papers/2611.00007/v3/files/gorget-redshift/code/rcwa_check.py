"""grcwa（RCWA）の検算: 横に一様な層だけなら、joint_search_types.refl（転送行列）と反射率が一致するはず。
雑種の喉、型II、補正なし。入射は空気、出射はケラチン（転送行列と同じ境界）。grcwa は誘電率の虚部の符号が逆の決まりなので共役を渡す。"""
import numpy as np, grcwa
import table2_model as m
from joint_search_types import stack, refl, TYPES
air, cor, ker, lay, mel, ptt = m.T2[('hybrid', 'gorget')]
L = stack(air, cor, ker, lay, mel, ptt); frac = TYPES['II']
def rcwa_R(lam):
    nk, nm = m.n_ker(lam), m.n_mel(lam); fk, fm, fa = frac
    ne = fk*nk + fm*nm + fa
    obj = grcwa.obj(11, [1.0, 0], [0, 1.0], 1/lam, 0.0, 0.0, verbose=0)   # 長さの単位は nm、横の周期 1nm（一様なので任意）
    obj.Add_LayerUniform(0, 1.0)   # 入射側は空気（転送行列の (B-C)/(B+C) は n0=1）
    for kind, d in L:
        obj.Add_LayerUniform(d/1.0, np.conj((nk if kind == "k" else ne)**2))
    obj.Add_LayerUniform(0, np.conj(nk**2))
    obj.Init_Setup(); obj.MakeExcitationPlanewave(1, 0, 0, 0, order=0)
    R, T = obj.RT_Solve(normalize=1)
    return float(np.real(R))
from joint_search import lams
Rt = refl(L, frac, 0.0)
for i in range(0, len(lams), max(1, len(lams)//8)):
    print(f'{lams[i]:.0f}nm 転送行列 {Rt[i]:.4f}  RCWA {rcwa_R(lams[i]):.4f}')
