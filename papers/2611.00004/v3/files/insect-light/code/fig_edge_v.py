# 横の境目 d*/r* と飛ぶ速さ v（ぶれなし、灯りの高さの帯）。lateral_edge_v_1109.jsonl
import os; EN=os.environ.get('FIG_LANG')=='en'; T=lambda ja,en: en if EN else ja  # FIG_LANG=en で英語の図（*_en.png）
import json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fp='/mnt/c/Windows/Fonts/YuGothM.ttc'; fm.fontManager.addfont(fp); plt.rcParams['font.family']=[fm.FontProperties(fname=fp).get_name(),'sans-serif']
rows=[json.loads(l) for l in open('lateral_edge_v_1109.jsonl')]
fig,ax=plt.subplots(figsize=(5.2,4))
for IB,c,m in ((64.0,'#1f5fa8','o'),(16.0,'#9cc3ea','s')):
    d=[r for r in rows if r['IB']==IB]
    ax.plot([r['speed'] for r in d],[r['edge_over_rs'] for r in d],marker=m,color=c,lw=2,label=T(f'I/B = {IB:.0f}（r* = {IB**0.5:.0f} m）',f'I/B = {IB:.0f} (r* = {IB**0.5:.0f} m)'))
v=np.array([0.6,7]); ax.plot(v,2.84*(v/1.5)**-0.5,'--',color='#888',lw=1,label=T('速さの −1/2 乗','−1/2 power of speed'))
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xticks([0.75,1.5,3,6]); ax.set_xticklabels(['0.75','1.5','3','6'])
ax.set_yticks([1,2,3,4]); ax.set_yticklabels(['1','2','3','4'])
ax.set_xlabel(T('飛ぶ速さ v (m/s)','flight speed v (m/s)')); ax.set_ylabel(T('横の境目 d* / r*','lateral edge d* / r*')); ax.grid(alpha=.3); ax.legend(frameon=False,fontsize=9)
for s in ('top','right'): ax.spines[s].set_visible(False)
ax.set_title(T('横の境目は飛ぶ速さの −1/2 乗で縮み、r* によらない','The lateral edge shrinks as the −1/2 power of flight speed, independent of r*'),fontsize=10)
fig.tight_layout(); fig.savefig(T('fig_edge_v.png','fig_edge_v_en.png'),dpi=150); print('saved')
