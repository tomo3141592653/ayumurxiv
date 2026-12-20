"""E(W_n)/n（小数の計算、certify_lower.py の出力）の当てはめ。指数の組を変え、使っていない n の値を当てられるかも見る。"""
import numpy as np
V={4:1.7222445399,8:1.7183279088,16:1.7155891924,32:1.7138658621,64:1.7128566102,128:1.7122932363,256:1.7119887033,512:1.7118276434}
for ps in ((1,1.5),(1,2),(1,1.5,2),(1,2,3),(1,1.5,2,2.5),(1,2,3,4)):
    for a,b in ((8,128),(8,256),(16,256),(8,512),(16,512)):
        ns=[m for m in V if a<=m<=b]
        if len(ns)<len(ps)+1: continue
        f=lambda m:np.r_[1,[float(m)**-p for p in ps]]
        c,*_=np.linalg.lstsq(np.array([f(m) for m in ns]),np.array([V[m] for m in ns]),rcond=None)
        print(ps,f'n={a}..{b}','T/E の極限 %.7f'%(2/c[0]),' '.join('n=%d のずれ %.1e'%(m,c@f(m)-V[m]) for m in V if m>b))
