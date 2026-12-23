"""C_1=...=C_N=0 で大きさ 1/N のずれを持つ h の構成の検算。使い方: check_optimal_exponent.py N
S(k)=(1/N)(k-1/2)prod_{n=1}^N (k-n-1/2)/(k+n+1/2) / [((k+1/2)^2+1) prod_j (k+b_j)] = sum w_j/(k+b_j)
omega = sum w_j Omega_{b_j},  Omega_b = b/(b^2-1/4) (1+sinh x (P Q)_x) [次数 b-1/2],  u=4 omega=-(Y sinh x)'/sinh x, q=Y'
確かめること: C[h](k)=S(k)（k=l+1/2 と一般の k）、N sup|q|, N sup|Y|, sup e^x|q|, sup |q'|/min(x,e^-x)"""
import sys, numpy as np, mpmath as mp
mp.mp.dps=40; N=int(sys.argv[1]); mpf=mp.mpf
ex=[mpf(9)/4,mpf(11)/4,mpf(13)/4,mpf(15)/4,mpf(17)/4]
num=[mpf(1)/2]+[n+mpf(1)/2 for n in range(1,N+1)]; pol=[mp.mpc(.5,1),mp.mpc(.5,-1)]+[n+mpf(1)/2 for n in range(1,N+1)]+ex
def S(k): return mp.fprod(k-a for a in num)/mp.fprod(k+b for b in pol)/N
w=[mp.fprod(-b-a for a in num)/mp.fprod(c-b for j,c in enumerate(pol) if j!=i)/N for i,b in enumerate(pol)]
def PQ(nu,z):                         # P,Q と z 微分（Q は 1/z^2 の超幾何、P は (1-z)/2 の超幾何）
    f=lambda v:(mp.hyp2f1(-v,v+1,1,(1-z)/2), mp.sqrt(mp.pi)*mp.gamma(v+1)/mp.gamma(v+1.5)/(2*z)**(v+1)*mp.hyp2f1(v/2+1,(v+1)/2,v+1.5,1/z**2))
    P,Q=f(nu); P1,Q1=f(nu+1); c=(nu+1)/(z*z-1); return P,Q,c*(P1-z*P),c*(Q1-z*Q)
gx,gw=np.polynomial.legendre.leggauss(12); ed=np.r_[0,.15,.5,np.arange(1,14.1,.75)]
X=[];W=[]
for a,b in zip(ed[:-1],ed[1:]): X+=list((a+b)/2+(b-a)/2*gx); W.append((b-a)/2)
om=[]; tst=[mpf(3)/2,N+mpf(1)/2,N+mpf(3)/2,mpf('0.8')]; NK=[]
for x in X:
    z=mp.cosh(mpf(x)); s2=z*z-1; t=mpf(0)
    for i,b in enumerate(pol):
        if i==1: continue
        P,Q,p,q=PQ(b-mpf(1)/2,z); O=b/(b*b-mpf(1)/4)*(1+s2*(p*Q+P*q)); t+=mp.re(w[i]*O)*(2 if i==0 else 1)
    om.append(float(t)); r=[PQ(k-mpf(1)/2,z) for k in tst]; NK.append([float(-s2**1.5*v[2]*v[3]) for v in r])
X=np.array(X); u=4*np.array(om); f=u*np.sinh(X)
# 区分的な補間の積分で I(x)=int_0^x u sinh
V=np.vander(gx,12,increasing=True); IV=np.array([[(g**(k+1)-(-1)**(k+1))/(k+1) for k in range(12)] for g in gx])@np.linalg.inv(V); DV=np.array([[k*g**(k-1) if k else 0 for k in range(12)] for g in gx])@np.linalg.inv(V)
I=np.zeros_like(X); acc=0
for j,h in enumerate(W): sl=slice(12*j,12*j+12); I[sl]=acc+h*IV@f[sl]; acc+=h*gw@f[sl]
Y=-I/np.sinh(X); q=-u-Y/np.tanh(X); dq=np.concatenate([DV@q[12*j:12*j+12]/h for j,h in enumerate(W)])
ww=np.concatenate([h*gw for h in W]); C=ww@(q[:,None]*np.array(NK))
print('N',N,'C[h](k)',C,'S(k)',[float(mp.re(S(k))) for k in tst])
k=X>.02
print('  N sup|q|',N*abs(q).max(),'N sup|Y|',N*abs(Y).max(),'sup e^x|q|',(abs(q)*np.exp(X))[X<11].max(),'sup q\'/min',(abs(dq)/np.minimum(X,np.exp(-X)))[k&(X<10)].max())
