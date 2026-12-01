# 図5の下書き: 放した距離ごとの戻る割合（台を1にそろえる）。模型 r*=10 m、到達。実測 Truxa & Fiedler 2012（Bayreuth、15 W BL×2）
import os; EN=os.environ.get('FIG_LANG')=='en'; T=lambda ja,en: en if EN else ja  # FIG_LANG=en で英語の図（*_en.png）
import json, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fp='/mnt/c/Windows/Fonts/YuGothM.ttc'; fm.fontManager.addfont(fp); plt.rcParams['font.family']=[fm.FontProperties(fname=fp).get_name()]
fig,ax=plt.subplots(figsize=(6.4,4.4))
for fn,lab,c,m in (('release_I100_c1_1109.jsonl',T('模型: DLR（r*=10 m）','model: DLR (r* = 10 m)'),'#1f5fa8','o'),('release_I49_1109.jsonl',T('模型: DLR（r*=7 m）','model: DLR (r* = 7 m)'),'#5dade2','o'),('release_taxis8_1109.jsonl',T('模型: 走光性 8/s（r*=10 m）','model: phototaxis 8/s (r* = 10 m)'),'#7f8c8d','s'),('release_taxis2_1109.jsonl',T('模型: 走光性 2/s（r*=10 m）','model: phototaxis 2/s (r* = 10 m)'),'#bdc3c7','^')):
    R=[json.loads(l) for l in open(fn)]; h0=R[0]['hit']
    ax.plot([r['d'] for r in R],[r['hit']/h0 for r in R],marker=m,color=c,lw=2,ms=6,label=lab)
p0=239/713
real=[(2.5,85/254),(8,75/243),(13,79/216),(18,13/90),(31,4/48)]
ax.plot([d for d,_ in real],[v/p0 for _,v in real],'D',color='#e67e22',ms=8,label=T('実測 Truxa & Fiedler 2012（台 0〜15 m を 1）','measured, Truxa & Fiedler 2012 (plateau 0–15 m = 1)'))
ax.set_xlabel(T('灯りから放した距離 d [m]','release distance from lamp d [m]')); ax.set_ylabel(T('戻る割合（灯りのそばの値を 1）','return fraction (value near the lamp = 1)'))
ax.set_title(T('灯りから遠い側では、どれも距離に反比例して減る','Far from the lamp, every curve falls in inverse proportion to distance'),fontsize=11)
ax.set_ylim(0,1.15); ax.legend(fontsize=8,frameon=False); ax.grid(True,alpha=0.2)
fig.tight_layout(); fig.savefig(T('fig_release.png','fig_release_en.png'),dpi=140); print('saved')
