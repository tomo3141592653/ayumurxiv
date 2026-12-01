"""ANATOBIRD 風の層の組み方（Valencia-Palacios 2026 補足 図S4）で、喉に固有の残差（喉−頭頂）が変わるかを見る。
メラノソームの層を、殻と空気に分けず、厚さ D=2*mel+air の一様な層とし、屈折率を体積分率で平均する:
  n = fk*n_ker + fm*n_mel + fa*1   型I (0.05,0.40,0.55) 型II (0.05,0.30,0.65) 型III (0.025,0.025,0.95)
層のあいだはケラチン ker、表面は皮層 cortex、いちばん上の板は厚さ pttop の同じ平均の層。
指標は主なローブの重心（centroid_peak.both と同じ定義）。実測は residual_map.EMP。"""
import numpy as np, table2_model as m
from residual_map import EMP
lams = np.arange(300, 1301, 2.0)
TYPES = {'I': (0.05, 0.40, 0.55), 'II': (0.05, 0.30, 0.65), 'III': (0.025, 0.025, 0.95)}
def refl(L, frac):
    fk, fm, fa = frac; R = []
    for l in lams:
        nk, nm = m.n_ker(l), m.n_mel(l)
        M = np.eye(2, dtype=complex)
        for kind, d in L:
            n = nk if kind == 'k' else fk*nk + fm*nm + fa
            dl = 2*np.pi*n*d/l
            M = M @ np.array([[np.cos(dl), 1j*np.sin(dl)/n], [1j*n*np.sin(dl), np.cos(dl)]])
        B = M[0, 0] + M[0, 1]*nk; C = M[1, 0] + M[1, 1]*nk
        r = (B - C)/(B + C); R.append(abs(r)**2)
    return np.array(R)
def cen(R):
    i = int(np.argmax(R)); h = R[i]/2; a = b = i
    while a > 0 and R[a-1] > h: a -= 1
    while b < len(R)-1 and R[b+1] > h: b += 1
    w = R[a:b+1]; return lams[i], float((lams[a:b+1]*w).sum()/w.sum())
def stack(air, cortex, ker, layers, mel, pttop):
    D = 2*mel + air
    L = [('k', cortex), ('e', pttop), ('k', ker)]
    for i in range(layers-1):
        L += [('e', D)]
        if i < layers-2: L += [('k', ker)]
    return L
for t, frac in TYPES.items():
    print(f'--- 型{t} {frac}')
    c = {}
    for patch in ('gorget', 'crown'):
        for sp in ('branickii', 'hybrid', 'gularis'):
            pk, ce = cen(refl(stack(*m.T2[(sp, patch)]), frac))
            c[(sp, patch)] = ce
            print(f'  {sp:9s} {patch:6s} 山 {pk:5.0f}  重心 {ce:5.0f}  実測 {EMP[(sp,patch)]}  差 {ce-EMP[(sp,patch)]:+5.0f}')
    for sp in ('branickii', 'hybrid', 'gularis'):
        g = c[(sp,'gorget')]-EMP[(sp,'gorget')]; k = c[(sp,'crown')]-EMP[(sp,'crown')]
        print(f'  {sp:9s} 喉に固有の残差（喉の差−頭頂の差） {g-k:+.0f}')
