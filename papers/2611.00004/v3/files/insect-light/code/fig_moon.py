# 図4の下書き: 見える距離 Rc と新月/満月の捕獲比（到達、k=16、新月 r*=20 m）。実測 Yela & Holyoak 1997 の 2.2〜3.9 倍を帯で
import os; EN=os.environ.get('FIG_LANG')=='en'; T=lambda ja,en: en if EN else ja  # FIG_LANG=en で英語の図（*_en.png）
import json, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fp='/mnt/c/Windows/Fonts/YuGothM.ttc'; fm.fontManager.addfont(fp); plt.rcParams['font.family']=[fm.FontProperties(fname=fp).get_name()]
def ratio(fn,Rc):
    R=[json.loads(l) for l in open(fn)]; d={r['I']:r['sig_hit'] for r in R if r.get('Rc')==Rc}
    return d[400.0]/d[3.2] if 400.0 in d and 3.2 in d else None
thin={None:146.52/18.37}
for fn,Rc in (('occl10_1109.jsonl',10.0),('occl5_1109.jsonl',5.0)):
    R=[json.loads(l) for l in open(fn)]; d={r['I']:r['sig_hit'] for r in R if r['zhi']==3.0}; thin[Rc]=d[400.0]/d[3.2]
for Rc in (2.0,20.0,40.0):
    v=ratio('rcsweep_1109.jsonl',Rc)
    if v: thin[Rc]=v
xs=sorted([k for k in thin if k]); ys=[thin[k] for k in xs]
fig,ax=plt.subplots(figsize=(6.4,4.4))
ax.axhspan(2.2,3.9,color='#f0c27a',alpha=0.4,label=T('実測 Yela & Holyoak 1997（森の空き地）','measured, Yela & Holyoak 1997 (forest clearing)'))
ax.semilogx(xs,ys,'o-',color='#c0392b',lw=2,ms=7,label=T('模型: 地面近くの虫（0.5〜3 m）','model: near-ground insects (0.5–3 m)'))
ax.axhline(thin[None],color='#c0392b',ls='--',lw=1); ax.text(xs[0],thin[None]*1.05,T(f'見える距離の制限なし {thin[None]:.1f}',f'no visibility limit {thin[None]:.1f}'),color='#c0392b',fontsize=9)
ax.axhline(125**0.5,color='#777',ls=':',lw=1); ax.text(xs[0],125**0.5*1.03,T('幾何の予想 √125≈11','geometric expectation √125 ≈ 11'),color='#777',fontsize=9)
ax.set_xlabel(T('灯りが見える距離 Rc [m]（新月の r* = 20 m）','visibility Rc [m] (new-moon r* = 20 m)')); ax.set_ylabel(T('新月 / 満月 の捕獲比（わなに入る虫）','new-moon / full-moon ratio (hits)'))
ax.set_ylim(1,13); ax.set_title(T('灯りが見える距離が短いほど、月の効果は小さくなる','The shorter the visibility of the lamp, the smaller the moon effect'),fontsize=11)
ax.legend(fontsize=8,frameon=False,loc='lower right'); ax.grid(True,which='both',alpha=0.2)
fig.tight_layout(); fig.savefig(T('fig_moon.png','fig_moon_en.png'),dpi=140); print({k:round(v,2) for k,v in thin.items()})
