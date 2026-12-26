"""review-1.md の反例を別の方法（実空間の格子で直に積分）で確かめる"""
import numpy as np
from numpy.polynomial.legendre import leggauss
# (1) 非コンパクト R: 上3点を実数の格子、面を貫く核を畳み込み
def nc(h,L=13.,m=261,q=2.,kd=100.,lam=1e-3):
    x=np.linspace(-L,L,m);F=lambda t:np.exp(-t*t/2)
    i,c,j=np.meshgrid(x,x,x,indexing='ij',sparse=True)
    v=F(i)*h(c-i)*F(j-c)*h(j)*np.exp(-lam*(i*i/2*0+c*c/2))
    def Z(*Q):
        u=v
        for ax,qq in enumerate(Q):
            K=np.exp(-kd*(x[:,None]-x[None]-q*qq)**2/2); u=np.moveaxis(np.tensordot(K,u,(1,ax)),0,ax)
        return float((v*u).sum())
    return np.log(Z(1,1,1)*Z(0,1,0)/Z(1,1,0)/Z(0,1,1))
mix=lambda t:.5*np.exp(-t*t/2)+.5*np.exp(-t*t/20); ga=lambda t:np.exp(-.3*t*t/2)
print('非コンパクト R: 混合の h  D=%.5f / %.5f(粗い格子)   ガウスの h  D=%+.5f'%(nc(mix),nc(mix,m=183),nc(ga)))
# (2) D=4 南部・後藤 1セル, n=2, x=(r,0) y=(p,s)
def gl(a,b,n): t,w=leggauss(n); return (b-a)/2*t+(a+b)/2,(b-a)/2*w
for b in (1.,3.):
    R=40/b; u,w=gl(0,1,160); r=R*u**2; wr=w*2*u*R; r2=np.concatenate([-r[::-1],r]); w2=np.concatenate([wr[::-1],wr])
    X=r[:,None,None];P=r2[None,:,None];S=r2[None,None,:]
    e=np.exp(-b*(np.sqrt(1+X*X+P*P+S*S+X*X*S*S)-1))
    Zxy=2*np.pi*np.einsum('i,j,k,ijk->',wr*r,w2,w2,e); Zx=2*np.pi*(wr*r*np.exp(-b*(np.sqrt(1+r*r)-1))).sum()
    print('NG n=2 1セル b=%g D=%.6f 式 %.6f'%(b,np.log(Zxy/Zx**2),np.log(b*(b+2)/(b+1)**2)))
# (3) 一様な正方格子 D=3 南部・後藤の MMI と SSA。C=z, A=z+e1, B=z+e2 (前進差分のセル)
def mm(b,n=100):
    L=30/b+6/np.sqrt(b); u,w=gl(-1,1,n); g=L*np.sinh(5*u)/np.sinh(5); wg=w*5*L*np.cosh(5*u)/np.sinh(5)
    pos={'C':(0,0),'A':(1,0),'B':(0,1)}
    def Z(T):
        ax={k:i for i,k in enumerate(T)}
        def H(p):
            for k in T:
                if pos[k]==p: s=[1]*len(T); s[ax[k]]=-1; return g.reshape(s)
            return np.zeros([1]*len(T))
        E=0
        for i in range(-1,2):
            for j in range(-1,2):
                h0=H((i,j)); E=E+np.sqrt(1+(H((i+1,j))-h0)**2+(H((i,j+1))-h0)**2)-1
        W=np.exp(-b*E)*np.ones([n]*len(T))
        for _ in T: W=np.tensordot(W,wg,(0,0))
        return float(W)
    l={T:np.log(Z(T)) for T in ('A','B','C','AB','AC','BC','ABC')}
    return l['A']+l['B']+l['C']+l['ABC']-l['AB']-l['AC']-l['BC'], l['ABC']+l['C']-l['AC']-l['BC']
for b in (3,1,.1): print('NG D=3 一様 b=%g  MMI=%.5f (点100) %.5f (点140)  SSA=%.5f'%(b,mm(b)[0],mm(b,140)[0],mm(b)[1]))
