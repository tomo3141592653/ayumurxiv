"""図: UD2017 表IV の b1(K)（太さ r に対する ln C_K の減り方）と理想結び目のロープ長（Ashton ほか 2011）。"""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np, sys
sys.path.insert(0, __file__.rsplit('/',1)[0])
from ud_b1 import B1, E, ROP
ks=list(B1); x=np.array([ROP[k] for k in ks]); y=np.array([B1[k] for k in ks]); e=np.array([E[k] for k in ks])
b,a=np.polyfit(x,y,1)
fig,ax=plt.subplots(figsize=(4.6,3.4),dpi=200)
OFF={'61':(6,-6),'62':(-6,5),'63':(6,3),'71':(-6,3),'72':(-14,12),'73':(-6,-14),'74':(-8,22),'75':(14,6),'76':(14,-8),'77':(6,4)}
LEAD={'72','73','74','75','76'}
col={4:'#2a6fdb',5:'#1a9e77',6:'#d95f02',7:'#7570b3'}
for k,xi,yi,ei in zip(ks,x,y,e):
    ax.errorbar(xi,yi,yerr=ei,fmt='o',ms=4.5,color=col[int(k[0])],capsize=0,lw=1)
    dx,dy=OFF.get(k,(4,3)); lead=k in LEAD
    ax.annotate(f'${k[0]}_{k[1]}$',(xi,yi),xytext=(dx,dy),textcoords='offset points',fontsize=7,
                ha='right' if dx<0 else 'left',va='center',
                arrowprops=dict(arrowstyle='-',lw=0.4,color='#888',shrinkA=1,shrinkB=3) if lead else None)
xx=np.linspace(40,68,2); ax.plot(xx,a+b*xx,'-',color='#555',lw=1,zorder=0)
ax.set_xlabel('ropelength of the ideal knot, Rop$_K$'); ax.set_ylabel('$b_1(K)$')
ax.text(41,52,f'$b_1 = {a:.1f} + {b:.3f}\\,$Rop', fontsize=8)
for c in (4,5,6,7): ax.plot([],[],'o',color=col[c],label=f'{c} crossings',ms=4.5)
ax.legend(fontsize=7,frameon=False,loc='lower right'); ax.spines[['top','right']].set_visible(False)
fig.tight_layout(); out=__file__.rsplit('/',2)[0]+'/paper/fig_b1_rop.png'; fig.savefig(out); print(out, a, b)
