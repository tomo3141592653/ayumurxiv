"""S の点を内点に持つ鎖を外す一歩で残る、数の不等式を総当たりで確かめる。
(1+µ_{h+ε}(mH))·(1+Σ_{i=0}^{s} T(g_i)) + [x∉S](1+g_0) + [y∉S](1+g_s) >= 1 + µ_{h+s}(mH+ε+Σg_i)
h=|S_H|>=1（x,y が S なら h に含む）、ε=[x∉S]+[y∉S]、mH = H の S∪{x,y} の外の点の数、s>=1、g_i>=0。H の位数 h+ε+mH >= 3。"""
import itertools
T=lambda g:g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
bad=0; tot=0; worst=None
import sys
HMIN=int(sys.argv[1]) if len(sys.argv)>1 else 1
for h in range(HMIN,7):
  for xo,yo in [(0,0),(1,0),(0,1),(1,1)]:
    eps=xo+yo
    if h+eps<2: continue           # x≠y はどちらも S'=S_H∪{x,y} に入る
    if xo==0 and yo==0 and h<2: continue
    for mH in range(0,9):
      if h+eps+mH<3: continue
      for s in range(1,5):
        for g in itertools.product(range(0,6),repeat=s+1):
          tot+=1
          kH=h+eps+mH
          Lxy=1+mu(h+eps,mH); Lx=1+mu(h+xo,kH-h-xo); Ly=1+mu(h+yo,kH-h-yo)
          c=-1+sum(T(x) for x in g[1:-1])+T(g[0]-1 if g[0]>0 else -1 if False else g[0]-1)*(g[0]>0)+T(g[-1]-1)*(g[-1]>0)
          if c>=0: lhs=c*Lxy+Lx*(1+g[-1])+Ly*(1+g[0])
          else: lhs=max(Lx*g[-1]+Ly*(1+g[0]),Lx*(1+g[-1])+Ly*g[0])   # β_xy <= min(β_x,β_y) で −β_xy を打ち消す
          lhs=max(lhs,(1+mu(h+eps,mH))*(1+sum(T(x) for x in g))+xo*(1+g[0])+yo*(1+g[-1]))
          rhs=1+mu(h+s,mH+eps+sum(g))
          if lhs<rhs:
            bad+=1
            if bad<=5 or (sum(g)>0 or xo+yo<2): print("反例",dict(h=h,x外=xo,y外=yo,mH=mH,s=s,g=g),lhs,rhs)
          d=lhs-rhs
          if worst is None or d<worst[0]: worst=(d,h,xo,yo,mH,s,g)
print("組",tot,"反例",bad,"最小の差",worst)
