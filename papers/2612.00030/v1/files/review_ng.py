"""査読: D>=4 の南部・後藤の重み exp(-b sqrt(det(1+dh.dh))) は D>=0 を破る。
直角三角形のセル (0,x,y): Y=[[x.x,x.y],[x.y,y.y]]。x in A\\B, y in B\\A。
on-site の重み: 一様な正方格子の前進差分では exp(-b[sqrt(1+2x^2)+sqrt(1+x^2)])（x の残り2セル）。
半径2つと角度の3次元求積。"""
import numpy as np
from numpy.polynomial.legendre import leggauss
def D(b,n,lattice,Nr=160,Nt=80):
    m=(4*b if lattice else b); R=np.sqrt(90/m)+45/m
    u,w=leggauss(Nr); r=(u+1)/2*R; w=w*R/2
    u,wt=leggauss(Nt); th=(u+1)/2*np.pi; wt=wt*np.sin(th)**(n-2); wt/=wt.sum()
    on=np.exp(-b*(np.sqrt(1+2*r*r)+np.sqrt(1+r*r)-2)) if lattice else np.ones(Nr)
    mu=w*r**(n-1)*on
    X=r[:,None,None]**2; Y=r[None,:,None]**2; s=np.sin(th)[None,None,:]**2
    k=(np.exp(-b*(np.sqrt(1+X+Y+X*Y*s)-1))*wt).sum(-1)
    one=(mu*np.exp(-b*(np.sqrt(1+r*r)-1))).sum()
    return np.log(mu@k@mu/one**2)
for lat in (False,True):
    for n in (2,3,4,8):
        for b in (.3,1,3,10,30,100):
            d=D(b,n,lat); d2=D(b,n,lat,240,120)
            pred=(-7/256/b**2 if lat else -1/b**2) if n==2 else (-n*(n-2)/64/b if lat else -n*(n-2)/4/b)
            print('格子' if lat else '三角形1枚',f'n={n} b={b:5} D={d:.6e} (細かい求積 {d2:.6e}) 大きい b の予想 {pred:.3e}')
