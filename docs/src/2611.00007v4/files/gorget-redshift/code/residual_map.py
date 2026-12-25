"""査読(11/16 RETHINK)の次の一手: 寸法の補正倍率 s（層の法線方向の長さを一律 s 倍）× メラニン屈折率の実部 A の2次元格子で、
模型の山 − 実測の山（喉・頭頂・尾 × 3個体）の残差を出す。実測の山は図4d–f・図1から目で読んだ値（±10〜15nm）。
"""
import numpy as np, table2_model as m
lams = np.arange(400, 1001, 2.0)
# 実測の主な山（目読み）。尾の gularis は山が浅く不確か
EMP = {('branickii','gorget'):636, ('gularis','gorget'):648, ('hybrid','gorget'):600,
       ('branickii','crown'):526, ('gularis','crown'):668, ('hybrid','crown'):518,
       ('branickii','tail'):498, ('gularis','tail'):615, ('hybrid','tail'):510}
# 11/16 08:41 図4 d–f を画素から読んだ値に置き換え（read_fig4.py、1画素≈4nm）。前の目読みは頭頂 gularis 590・尾 gularis 640・尾 branickii 520 と外れていた
def peak(v, s, A):
    air, cortex, ker, layers, mel, pttop = v
    m.n_mel = lambda l: A + 23700/l**2 - 1j*0.56*np.exp(-l/270)
    R = m.refl(lams, m.stack(air*s, cortex*s, ker*s, layers, mel*s, pttop*s, fa=0.8))
    return lams[np.argmax(R)]
if __name__ == '__main__':
    S = [1.0, 0.95, 0.9, 0.85, 0.8, 0.75]
    AA = [1.648, 1.55, 1.45]
    print('s\\A ' + ''.join(f'{A:>22.3f}' for A in AA))
    for patch in ('gorget','crown','tail'):
        print('==', patch)
        for s in S:
            cells = []
            for A in AA:
                res = [peak(m.T2[(sp,patch)], s, A) - EMP[(sp,patch)] for sp in ('branickii','hybrid','gularis')]
                cells.append(f'{np.mean(res):+6.0f} ({",".join(f"{r:+.0f}" for r in res)})')
            print(f'{s:4.2f} ' + ' '.join(f'{c:>22s}' for c in cells))
