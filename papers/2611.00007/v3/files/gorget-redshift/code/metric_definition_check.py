"""実測と模型で山の定義をそろえたら主な指標（補正なし）がどう動くか。
(1) 今まで: 模型=重心（400〜800nm の最大の山、半値まで、範囲は切らない）、実測=最高点（read_fig4.py）
(2) 両方とも重心: 実測は read_fig4_centroid.py の値。模型も実測と同じく 420〜700nm に切った曲線で重心を取る
(3) 両方とも最高点: 模型は 420〜700nm の最高点、実測は最高点"""
import io, math, contextlib, numpy as np
import table2_model as m
from residual_map import EMP as EMP_MAX
with contextlib.redirect_stdout(io.StringIO()):
    import read_fig4_centroid as C
EMP_CEN = {(sp, p): v[1] for (sp, p), v in C.res.items()}
CUT = {(sp, p): v[3] for (sp, p), v in C.res.items()}
lams = np.arange(300, 1301, 2.0)
def lobe(lam, R, lo, hi):
    win = (lam >= lo) & (lam <= hi); idx = np.flatnonzero(win)
    i = int(idx[np.argmax(R[win])]); h = R[i]/2; a = b = i
    while a > idx[0] and R[a-1] > h: a -= 1
    while b < idx[-1] and R[b+1] > h: b += 1
    w = R[a:b+1]; return lam[i], float((lam[a:b+1]*w).sum()/w.sum())
def cen_vis(R):           # ratio_gm_vis.py と同じ（範囲を切らない）
    win = (lams >= 400) & (lams <= 800)
    i = int(np.flatnonzero(win)[np.argmax(R[win])]); h = R[i]/2; a = b = i
    while a > 0 and R[a-1] > h: a -= 1
    while b < len(R)-1 and R[b+1] > h: b += 1
    w = R[a:b+1]; return float((lams[a:b+1]*w).sum()/w.sum())
SP = ('branickii', 'hybrid', 'gularis'); PARTS = ('gorget', 'crown', 'tail')
mod = {}
for sp in SP:
    for p in PARTS:
        R = m.refl(lams, m.stack(*m.T2[(sp, p)]))
        pk7, cen7 = lobe(lams, R, 420, 700)
        mod[(sp, p)] = dict(cen=cen_vis(R), cen7=cen7, pk7=pk7)
def metric(model_key, emp):
    out = []
    for sp in SP:
        q = {p: mod[(sp, p)][model_key]/emp[(sp, p)] for p in PARTS}
        out.append(q['gorget']/math.sqrt(q['crown']*q['tail']))
    return out
print('部位ごとの値（nm）: 模型 重心(切らない) / 重心(700で切る) / 最高点(420〜700)   実測 最高点 / 重心')
for sp in SP:
    for p in PARTS:
        d = mod[(sp, p)]
        print(f'  {sp:9s} {p:6s} 模型 {d["cen"]:5.0f} / {d["cen7"]:5.0f} / {d["pk7"]:5.0f}   実測 {EMP_MAX[(sp,p)]:5.0f} / {EMP_CEN[(sp,p)]:5.0f}' + ('  実測の半値が700で切れ' if CUT[(sp,p)] else ''))
for lab, mk, emp in (('(1) 今まで（模型 重心 / 実測 最高点）', 'cen', EMP_MAX),
                     ('(2) 両方 重心（700nm で切る）       ', 'cen7', EMP_CEN),
                     ('(3) 両方 最高点（420〜700nm）       ', 'pk7', EMP_MAX)):
    print(lab, ' / '.join(f'{x:.3f}' for x in metric(mk, emp)), '  （branickii / hybrid / gularis、反証の線 1.024）')
print('(4) 模型 重心(切らない) / 実測 重心 ', ' / '.join(f'{x:.3f}' for x in metric('cen', EMP_CEN)))
# 実測の半値が 700nm で切れた部位は重心が下に偏る。切れた部位だけ最高点に戻した版
EMP_MIX = {k: (EMP_MAX[k] if CUT[k] else EMP_CEN[k]) for k in EMP_CEN}
print('(5) (4) で切れた部位だけ実測 最高点 ', ' / '.join(f'{x:.3f}' for x in metric('cen', EMP_MIX)))
