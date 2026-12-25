"""Valencia-Palacios 2026 表2の寸法・空気の型で、「斜めの切片の伸び δ を打ち消す入射角 ÷ δ」を種ごとに計算する。
メラノソームを一様な実効媒質の層（厚さ b2、型 I/II/III の割合）と近似し、間にケラチン d、表面にケラチン c。
（ANATOBIRD の正確な層の並びは補足の式を写していないので近似。比が 1 に近いかどうかを見るのが目的）"""
import numpy as np
import table2_model as m
from incidence_vs_section import refl_theta, cen
FILL = {'I': (0.05, 0.40, 0.55), 'II': (0.05, 0.30, 0.65), 'III': (0.025, 0.025, 0.95)}
rows = [l.split('\t') for l in open('../src/scirep2026_table2.tsv').read().splitlines()[1:]]
def mel_layer(fill):
    fk, fm, fa = FILL[fill]
    return lambda l: fk*m.n_ker(l) + fm*m.n_mel(l) + fa*1.0
# table2_model の refl は 'a' 層に fa を使うので、層の屈折率を直接与える仕組みを足す
import incidence_vs_section as ivs
def build(c, b2, d, N, fill, s=1.0):
    return [('k', c*s, 0)] + sum(([('x'+fill, b2*s, 0)] + ([('k', d*s, 0)] if i < N-1 else []) for i in range(N)), [])
_orig = m.n_ker
def patch():
    # 'x型' の層を refl_theta が読めるように、kind 判定を差し替える
    src = ivs.refl_theta
    def refl(L, th):
        L2 = []
        for kind, d, fa in L:
            if kind.startswith('x'):
                fk, fm, fa_ = FILL[kind[1:]]
                # 実効媒質は 'a' 層（fa*1+(1-fa)*n_mel）で近似: ケラチン分は少ないので melanin 側に入れる
                L2.append(('a', d, fa_))
            else:
                L2.append((kind, d, fa))
        return src(L2, th)
    return refl
refl = patch()
patch_name = None
for r in rows:
    if len(r) < 10 or not r[1].replace('.', '').isdigit(): continue
    sp, c, b1, d, a, b2, N, fill, cm, dl = r[:10]
    c, d, b2, N = float(c), float(d), float(b2), int(N); delta = float(dl.rstrip('°'))
    if delta == 0: continue
    base = cen(refl(build(c, b2, d, N, fill), 0))
    st = build(c, b2, d, N, fill, 1/np.cos(np.radians(delta)))
    ths = np.arange(0, 80, 2.0); cs = [cen(refl(st, t)) for t in ths]
    back = ths[int(np.argmin([abs(x-base) for x in cs]))]
    print(f'{sp:16s} 型{fill:3s} δ{delta:3.0f}°  山 {base:4.0f}nm  打ち消す入射角 {back:3.0f}°  比 {back/delta:.2f}', flush=True)
