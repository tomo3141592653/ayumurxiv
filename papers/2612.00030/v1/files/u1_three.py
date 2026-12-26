"""3次元 U(1) の3マス (z4-charge 定理2 の N→∞)。極限の D と、有限の結合での D。整数スピン s_i,s_c,s_j が上、t が下。"""
import numpy as np
from scipy.special import ive, comb
s=np.arange(-60,61)
def lim(h,q,B):
    a=h(s)**2; b=h(s)*h(s+q); aB=sum(c*np.roll(a,-k) for k,c in B.items())  # (a*B)(s)=Σ B(k)a(s-k), k<=0
    aB=sum(c*h(s-k)**2 for k,c in B.items())
    return np.log((aB@b)**2/((aB@aB)*(b@b)))
print('極限の D (q=1,2)')
for beta in (.3,1,3,10,30):
    W=lambda x:ive(abs(x),beta)/ive(0,beta); V=lambda x:np.exp(-x*x/(2*beta))
    r=[lim(W,q,{-k:comb(q,k) for k in range(q+1)}) for q in (1,2)]
    r+=[lim(V,1,{0:1.,-1:1.})]          # Villain: ε→0 で k=0,-1 だけ残る (q=1)
    print(beta,'Wilson q=1 %.3e q=2 %.3e | Villain q=1 %.3e'%tuple(r))
def full(beta,eps,Lam,dl,S=7,vil=False):
    r=np.arange(-S,S+1)
    f=(lambda x,b:np.exp(-x*x/(2*b))) if vil else (lambda x,b:ive(abs(x),b)/ive(0,b))
    ss,cc,jj=np.meshgrid(r,r,r,indexing='ij')
    v=f(ss,eps)*f(ss,Lam)*0+1
    # i-c β, j-外 β, i-外 ε, c-j ε, c-外 Λ, 面を貫く δ
    v=f(ss-cc,beta)*f(jj,beta)*f(ss,eps)*f(cc-jj,eps)*f(cc,Lam)
    def Z(qi,qc,qj):
        x=v
        for ax,q in enumerate((qi,qc,qj)):
            K=f(r[:,None]-r[None]-q,dl); x=np.moveaxis(np.tensordot(K,x,(1,ax)),0,ax)
        return (v*x).sum()
    return np.log(Z(1,1,1)*Z(0,1,0)/Z(1,1,0)/Z(0,1,1))
print('有限で正の結合 (β,ε,Λ,δ) の D, 切り捨て S=7,9')
for p in ((1.5,1e-3,400,1e-6),(1.5,1e-2,400,1e-3),(1.5,.03,400,.01),(3,.03,400,.01)):
    print(p,'Wilson %.5e %.5e'%(full(*p),full(*p,S=9)))
for p in ((1.5,.05,400,.03),(3,.08,400,.05)): print(p,'Villain %.5e %.5e'%(full(*p,vil=True),full(*p,S=9,vil=True)))
