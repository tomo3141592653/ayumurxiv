"""図4 d–f（実測）を、模型と同じ定義の重心で読み直す（11/17 補足資料づくりで見つかった食い違いへの対応）。
read_fig4.py は実測の「一番高い点」を取っていたが、模型の側（ratio_gm_vis.py）は「最大の点の両側で半分の高さまでの重み付き平均」。
縦軸は 0 から始まらないので、目盛りの画素の行（拡大して目で読んだ値、元画像の行）から反射率 % に直してから半分の高さを取る。
実測の曲線は 700nm で切れるので、山の半分の高さが 700nm より長い側に届かないまま切れた場合は「切れ」と印を付ける。"""
import numpy as np
from PIL import Image
im = np.asarray(Image.open('../src/rsos221603f04.jpg').convert('RGB')).astype(int)
H, W, _ = im.shape
def mask(p, kind):
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    if kind == 'green':  return (g > r + 50) & (g > b + 10)
    if kind == 'orange': return (r > g + 50) & (g > b + 10)
    if kind == 'purple': return (b > r + 25) & (b > g + 25) & (abs(r - g) < 30)
cols = [(0.07, 0.36), (0.39, 0.68), (0.71, 1.0)]
# 目盛り（元画像の行）: パネルごとに (反射率 0 の行, 1% あたりの画素)
YCAL = {'d': (418.8, 10.75), 'e': (403.3, 1.682), 'f': (431.5, 11.65)}
Y0 = int(H*0.52)
res = {}
for k, (x0, x1) in zip('def', cols):
    p = im[Y0:int(H*0.93), int(W*x0):int(W*x1)]
    allm = mask(p, 'green') | mask(p, 'orange') | mask(p, 'purple')
    xs = np.nonzero(allm.any(axis=0))[0]; xa, xb = xs.min(), xs.max()
    nm = lambda x: 300 + (x - xa)*400/(xb - xa)
    z, ppp = YCAL[k]
    for c, lab in (('green', 'branickii'), ('orange', 'hybrid'), ('purple', 'gularis')):
        m = mask(p, c); lam, R = [], []
        for x in range(xa, xb + 1):
            ys = np.nonzero(m[:, x])[0]
            if len(ys): lam.append(nm(x)); R.append((z - (Y0 + ys.min()))/ppp)
        lam, R = np.array(lam), np.array(R)
        ok = lam > 420; li, Ri = lam[ok], R[ok]; i = int(np.argmax(Ri)); h = Ri[i]/2
        a = i
        while a > 0 and Ri[a-1] > h: a -= 1
        b = i
        while b < len(Ri) - 1 and Ri[b+1] > h: b += 1
        cut = (b == len(Ri) - 1 and Ri[b] > h) or (a == 0 and Ri[a] > h)
        w = Ri[a:b+1]; cen = float((li[a:b+1]*w).sum()/w.sum())
        part = {'d': 'crown', 'e': 'gorget', 'f': 'tail'}[k]
        res[(lab, part)] = (li[i], cen, Ri[i], cut)
        print(f'{part:6s} {lab:9s} 最高点 {li[i]:5.0f}nm（{Ri[i]:5.1f}%）  重心 {cen:5.0f}nm  半値の範囲 {li[a]:.0f}〜{li[b]:.0f}nm' + ('  ← 700nm で切れ' if cut else ''))
