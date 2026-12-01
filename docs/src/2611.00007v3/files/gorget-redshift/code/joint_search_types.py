"""企画レビュー4回目の一手の続き: 体積分率で層を組む型 I・II・III（anatobird_style.py と同じ模型）ごとに、部位共通のつまみを同時に格子探索する。
つまみ（1羽の中で喉・頭頂・尾に共通）: メラニンの屈折率のずれ（n(600nm) 1.55〜1.75）、皮層×0/0.5/1、上の板 0=通常の層 D〜1=測定値。
空気の割合は型が決めるので動かさない。主ローブは joint_search.py と同じく、喉は 400〜1000nm、頭頂・尾は 400〜800nm の最大の山。"""
import itertools, math, numpy as np
import table2_model as m
from residual_map import EMP
from joint_search import lobe, lams, colored
TYPES = {'I': (0.05, 0.40, 0.55), 'II': (0.05, 0.30, 0.65), 'III': (0.025, 0.025, 0.95)}
def refl(L, frac, dn):
    fk, fm, fa = frac; R = []
    for l in lams:
        nk, nm = m.n_ker(l), m.n_mel(l) + dn
        M = np.eye(2, dtype=complex)
        for kind, d in L:
            n = nk if kind == 'k' else fk*nk + fm*nm + fa
            dl = 2*np.pi*n*d/l
            M = M @ np.array([[np.cos(dl), 1j*np.sin(dl)/n], [1j*n*np.sin(dl), np.cos(dl)]])
        B = M[0, 0] + M[0, 1]*nk; C = M[1, 0] + M[1, 1]*nk
        R.append(abs((B - C)/(B + C))**2)
    return np.array(R)
def stack(air, cortex, ker, layers, mel, pttop):
    D = 2*mel + air
    L = [('k', max(cortex, 0.001)), ('e', pttop), ('k', ker)]
    for i in range(layers-1):
        L += [('e', D)]
        if i < layers-2: L += [('k', ker)]
    return L
P = ('gorget', 'crown', 'tail'); HI = {'gorget': 1000}
n600 = m.n_mel(600.0).real
DN = np.linspace(1.55 - n600, 1.75 - n600, 5); CS = (0.0, 0.5, 1.0); PT = (0.0, 0.5, 1.0)
for t, frac in (TYPES.items() if __name__ == '__main__' else ()):
    for sp in ('branickii', 'hybrid', 'gularis'):
        rows = []
        for dn, cs, pt in itertools.product(DN, CS, PT):
            q = {}; ok = True
            for p in P:
                air, cor, ker, lay, mel, ptt = m.T2[(sp, p)]
                D = 2*mel + air
                R = refl(stack(air, cs*cor, ker, lay, mel, D + pt*(ptt - D)), frac, dn)
                c, o = lobe(R, hi=HI.get(p, 800))
                q[p] = c/EMP[(sp, p)]; ok &= o and colored(R, HI.get(p, 800))
            rows.append((q['gorget']/math.sqrt(q['crown']*q['tail']), ok, dn, cs, pt, q))
        good = [r for r in rows if r[1]]
        print(f'型{t:3s} {sp:9s} 色の山が全部位にある点 {len(good)}/{len(rows)}、無い点を含めた最小 {min(r[0] for r in rows):.3f}', flush=True)
        b = min(good, key=lambda r: r[0])
        print(f'型{t:3s} {sp:9s} 最小 {b[0]:.3f}（n600={n600+b[2]:.2f} 皮層×{b[3]} 上の板 {b[4]}、色の山と主ローブ一致）'
              f' 喉/頭頂/尾 {b[5]["gorget"]:.3f}/{b[5]["crown"]:.3f}/{b[5]["tail"]:.3f}  最大 {max(r[0] for r in rows):.3f}', flush=True)
