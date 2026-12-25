"""Eliason et al. 2023 Table 2 の部位ごとの平均値で、1次元の多層膜模型の反射の山を計算する。
屈折率: メラニン n = 1.648 + 23700/λ² − i 0.56 exp(−λ/270)、ケラチン n = 1.532 + 5890/λ²（Stavenga 2015, Leertouwer 2011、Eliason 2020 と同じ）
板: 上下のメラニンの殻（mel）と、その間の空気の層（air）。空気の層は空気の体積割合 fa で平均した実効媒質（block 形の空気を想定）
構造: 表面のケラチン cortex → 上の板（pttop、中は空気 fa_top）→ ケラチン ker → [板 + ケラチン] ×(layers−1) → ケラチンの下地
"""
import numpy as np

def n_mel(l): return 1.648 + 23700/l**2 - 1j*0.56*np.exp(-l/270)
def n_ker(l): return 1.532 + 5890/l**2 + 0j

def refl(lams, layers):
    R = []
    for l in lams:
        M = np.eye(2, dtype=complex)
        for kind, d, fa in layers:
            n = n_ker(l) if kind == 'k' else (n_mel(l) if kind == 'm' else fa*1 + (1-fa)*n_mel(l))
            dl = 2*np.pi*n*d/l
            M = M @ np.array([[np.cos(dl), 1j*np.sin(dl)/n], [1j*n*np.sin(dl), np.cos(dl)]])
        ns = n_ker(l); n0 = 1
        B = M[0, 0] + M[0, 1]*ns; C = M[1, 0] + M[1, 1]*ns
        r = (n0*B - C)/(n0*B + C)
        R.append(abs(r)**2)
    return np.array(R)

# Table 2（nm）: air, cortex, ker, layers, mel, pttop
T2 = {
 ('branickii','crown'): (87,133,26,13,37,85), ('hybrid','crown'): (91,108,32,16,44,91), ('gularis','crown'): (101,146,32,11,39,123),
 ('branickii','gorget'): (126,173,39,9,52,168), ('hybrid','gorget'): (149,139,39,12,49,198), ('gularis','gorget'): (102,159,33,8,52,174),
 ('branickii','tail'): (90,64,25,5,40,165), ('hybrid','tail'): (89,52,17,3,44,165), ('gularis','tail'): (79,52,33,3,56,211),
}

def stack(air, cortex, ker, layers, mel, pttop, fa=0.8, fa_top=0.8):
    L = [('k', cortex, 0)]
    # 上の板: 厚さ pttop を殻 mel×2 と中身に分ける（中身が負なら中実の板）
    inner = max(pttop - 2*mel, 0)
    L += [('m', min(mel, pttop/2), 0), ('a', inner, fa_top), ('m', min(mel, pttop/2), 0), ('k', ker, 0)]
    for i in range(layers-1):
        L += [('m', mel, 0), ('a', air, fa), ('m', mel, 0)]
        if i < layers-2: L += [('k', ker, 0)]
    return L

if __name__ == '__main__':
    lams = np.arange(300, 1001, 2.0)
    for fa in (0.6, 0.8, 1.0):
        print(f'--- 空気層の空気の割合 fa={fa}')
        for k, v in T2.items():
            R = refl(lams, stack(*v, fa=fa))
            pk_all = lams[np.argmax(R)]
            vis = lams <= 700
            pk_vis = lams[vis][np.argmax(R[vis])]
            period = 2*v[4] + v[0] + v[2]
            print(f'{k[0]:9s} {k[1]:6s} 周期{period:4d}  山(300-1000) {pk_all:5.0f}  山(300-700) {pk_vis:5.0f}  R700={R[lams==700][0]:.2f} Rmax={R.max():.2f}')
