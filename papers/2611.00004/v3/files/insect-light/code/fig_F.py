# 図: σ/r*² を H/r*（層の厚さ/r*）に対して。I/B を変えた点と層の厚さを変えた点が一本の線に乗るか（査読4回目の任意の指摘）
import os; EN=os.environ.get('FIG_LANG')=='en'; T=lambda ja,en: en if EN else ja  # FIG_LANG=en で英語の図（*_en.png）
import json, math, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fp='/mnt/c/Windows/Fonts/YuGothM.ttc'; fm.fontManager.addfont(fp); plt.rcParams['font.family']=[fm.FontProperties(fname=fp).get_name(),'sans-serif']
fig,ax=plt.subplots(figsize=(6.4,4.6))
def pts(rows,H,col,mk,lab):
    xs=[H/math.sqrt(I) for I,_ in rows]; ys=[s/I for I,s in rows]; ax.loglog(xs,ys,mk,color=col,ms=8,label=lab,ls='none')
# I/B を変えた（近くに来る量、終了時判定 3 m）
pts([(4,38.81),(16,114.12),(64,406.93),(400,2089.15)],39.5,'#1f5fa8','o',T('厚い層 k=8（I/B を変える）','thick layer, k = 8 (I/B varied)'))
pts([(3.2,33.36),(400,2084.3)],39.5,'#4c8fd6','s',T('厚い層 k=16（I/B を変える）','thick layer, k = 16 (I/B varied)'))
pts([(3.2,24.65),(400,165.13)],2.5,'#c0392b','^',T('薄い層 k=16（I/B を変える）','near-ground layer, k = 16 (I/B varied)'))
# 層の厚さを変えた（I/B=64、k=8、一度でも 3 m 以内）
try:
    rows=[json.loads(l) for l in open('fscan_1109.jsonl')]
    ax.loglog([r['H_over_rs'] for r in rows],[r['F'] for r in rows],'D',color='#e0a400',mec='#7a5a00',ms=7,label=T('I/B = 64 k=8（層の上端を変える）','I/B = 64, k = 8 (layer top varied)'),ls='none')
except FileNotFoundError: pass
import numpy as np
xx=np.array([0.08,1.0]); ax.loglog(xx,3.5*xx,':',color='#555',lw=1); ax.text(0.17,0.3,T('F ∝ H/r*（σ ∝ r*·H、I/B の 0.5 乗）','F ∝ H/r* (σ ∝ r*·H, exponent 0.5 in I/B)'),color='#555',fontsize=9)
ax.set_xlabel(T('層の厚さ / r*（H/r*）','layer thickness / r* (H/r*)')); ax.set_ylabel(T('灯りの近くに来る面積 / r*²（σ/r*²）','arrival cross-section / r*² (σ/r*²)'))
ax.set_title(T('灯りの近くに来る面積は H/r* ≈ 1.4 まで層の厚さに比例し、その先で頭打ちになる','Arrivals grow in proportion to layer thickness up to H/r* ≈ 1.4 and then saturate'),fontsize=10)
ax.grid(True,which='both',alpha=.25); ax.legend(fontsize=8,frameon=False,loc='lower right')
for sp in ('top','right'): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(T('fig_F.png','fig_F_en.png'),dpi=150); print('saved')
