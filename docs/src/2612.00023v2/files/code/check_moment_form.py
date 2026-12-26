"""h の評価を 1/N（対数つき）にする証明で使う式の検算（約10秒）。X=sinh x, S=sinh(s/2), c=cosh(s/2)
Psi(r)=r K(r)/pi (r<1), K(1/r)/pi (r>1)（K は母数 r の完全楕円積分）
(a) P_{k-1/2}Q_{k-1/2}(cosh x)=int_0^oo e^{-ks} Psi(S/X)/S ds
(b) 2 cosh x int_0^oo Psi(S/X)(1+S^2)^{-3/2} dS = 1
(c) Omega_k(x)=int_0^oo e^{-ks} T_x(s) ds,  T_x=c-S+2cosh x [S int_S^oo Psi(S'/X)(1+S'^2)^{-3/2}dS' - Psi(S/X)/c]
(d) C(k)=gamma k+int omega' L_k dx, L_k=-sinh x (PQ)_x（h から直接積分した C と比べる）
(e) phi=e^{-s/2} として sup |phi e^{s/2} T|/(1+|log|1-r||) が x によらず有界か"""
import mpmath as mp, numpy as np
from scipy.special import ellipk
from scipy.integrate import quad
mp.mp.dps=20
Psi=lambda r: r*ellipk(r*r)/np.pi if r<1 else ellipk(1/r**2)/np.pi
def PQ(k,x):
    v=k-.5; z=mp.cosh(x); P=mp.hyp2f1(-v,v+1,1,(1-z)/2)
    Q=mp.sqrt(mp.pi)*mp.gamma(v+1)/mp.gamma(v+1.5)/(2*z)**(v+1)*mp.hyp2f1(v/2+1,(v+1)/2,v+1.5,1/z**2); return P*Q
def qd(f,pts):                          # 対数の特異点を端に置いて足す
    return sum(quad(f,a,b,epsabs=1e-11,epsrel=1e-10,limit=300)[0] for a,b in zip(pts[:-1],pts[1:]))
def tail(S,x):                          # int_S^oo Psi(S'/X)(1+S'^2)^{-3/2}dS'  (S'=tan t)
    X=np.sinh(x); f=lambda t: Psi(np.tan(t)/X)*np.cos(t); a=np.arctan(S); b=np.arctan(X); e=np.pi/2-1e-12
    return qd(f,[a,b,e] if a<b-1e-13 else [a,e])
def T(s,x):
    S,c,X=np.sinh(s/2),np.cosh(s/2),np.sinh(x); return np.exp(-s/2)+2*np.cosh(x)*(S*tail(S,x)-Psi(S/X)/c)
L=lambda k,x: float(-mp.sinh(x)*mp.diff(lambda y:PQ(k,y),x))
for x in (.3,1.,2.5):
    print('x',x,'(b)',2*np.cosh(x)*tail(0,x))
    for k in (.8,2.5):
        lap=lambda f: qd(f,[1e-12,2*x,2*x+3,2*x+45/k])
        a=lap(lambda s: np.exp(-k*s)*Psi(np.sinh(s/2)/np.sinh(x))/np.sinh(s/2))
        g,w=np.polynomial.legendre.leggauss(24); tot=0   # (c) は対数を t^3 の置換で和らげる
        for A,B,sg in ((0,2*x,-1),(2*x,2*x+4,1),(2*x+4,2*x+20/k+4,1)):
            u=(g+1)/2; l=B-A; ss=(B-l*u**3 if sg<0 else A+l*u**3); tot+=sum(w/2*3*u*u*l*np.array([np.exp(-k*s)*T(s,x) for s in ss]))
        print('  k',k,'(a)',a-float(PQ(k,x)),'(c)',tot,k/(k*k-.25)*(1-L(k,x)))
# (d) q=x^2 e^{-2x}(1-1.7x)
from numpy.polynomial.legendre import leggauss
g,w=leggauss(40); E=np.array([0,.3,1,2,3.5,5.5,8,11,15,20.]); xs=np.concatenate([(a+b)/2+(b-a)/2*g for a,b in zip(E,E[1:])]); ws=np.concatenate([(b-a)/2*w for a,b in zip(E,E[1:])])
q=lambda x:x**2*np.exp(-2*x)*(1-1.7*x); dq=lambda x:np.exp(-2*x)*(2*x-5.1*x**2-2*x**2+3.4*x**3)
Y=np.array([quad(q,0,x,epsabs=1e-13)[0] for x in xs]); gam=quad(q,0,40)[0]/2
om1=-(dq(xs)+q(xs)/np.tanh(xs)-Y/np.sinh(xs)**2)/4
def NN(k,x):
    v=k-.5; z=mp.cosh(x); s=mp.sinh(x); P=lambda y:mp.hyp2f1(-v,v+1,1,(1-mp.cosh(y))/2); Q=lambda y:PQ(k,y)/P(y)
    return float(-s*mp.diff(P,x)*mp.diff(Q,x))
for k in (1.5,2.2): print('(d) k',k,sum(ws*q(xs)*np.array([NN(k,x) for x in xs])),gam*k+sum(ws*om1*np.array([L(k,x) for x in xs])))
for x in (.03,.1,.3,1,2,4,7):
    r=[(abs(T(s,x))/(1+abs(np.log(abs(1-np.sinh(s/2)/np.sinh(x))))),s) for s in np.r_[np.linspace(1e-3,4*x,41)[:-1]+1e-4,2*x+np.linspace(.5,14,20)]]
    print('(e) x',x,'sup',max(r),' T e^{s/2} at far',T(2*x+10,x)*np.exp(5))
# (f) sin t=e^{-s/2} とし、T_x を奇・pi/2 で偶に延ばして Jackson 核 (sin(ku/2)/sin(u/2))^6 で均す。k*||T-J*T||_1 が x,k によらず有界か
n=6000; t=(np.arange(n)+.5)*2*np.pi/n; m=n//4; r=np.arange(1,4*n)
for x in (.05,.3,1,3,5):
    # J(S)=tail を S の格子で一度に求める（台形、X の近くを密に）
    ss=-2*np.log(np.sin(t[:m])); X=np.sinh(x); S=np.sinh(ss/2); c=np.cosh(ss/2)
    g=np.unique(np.r_[0,np.geomspace(1e-7,1e8,60001),X*(1+np.r_[-np.geomspace(1e-9,.5,4000),np.geomspace(1e-9,1,4000)]),S])
    ps=np.where(g<X,g/X*ellipk(np.minimum(g/X,1-1e-15)**2),ellipk(1/np.maximum(g/X,1+1e-15)**2))/np.pi*(1+g*g)**-1.5
    I=np.r_[0,np.cumsum((ps[1:]+ps[:-1])/2*np.diff(g))]; Tq=np.exp(-ss/2)+2*np.cosh(x)*(S*(I[-1]-np.interp(S,g,I))-np.array([Psi(a/X) for a in S])/c)
    full=np.r_[Tq,Tq[::-1]]; full=np.r_[full,-full]; out=[]
    for k in (8,16,32,64,128):
        u=np.arange(n)*2*np.pi/n; J=np.r_[k**6*1.,(np.sin(k*u[1:]/2)/np.sin(u[1:]/2))**6]; J/=J.sum()
        sm=np.fft.ifft(np.fft.fft(full)*np.fft.fft(J)).real; out.append(k*np.abs(full-sm).sum()*2*np.pi/n)
    print('(f) x',x,np.round(out,3))
# (g) PV int_0^oo Psi'(r) r^{w-1}dr と (1/2)G(1/2-z/2)G(1+z/2)/(G(1-z/2)G(1/2+z/2)), z=1-w（部分積分した (1-w) int Psi r^{w-2} で）
G=mp.gamma
for w in (.5,.5+2j):
    f=lambda r,p: p(((1-w)*Psi(r)*r**(w-2))); I=sum(qd(lambda r:f(r,p),[1e-12,1e-4,.1,1,2,50,1e4,1e9])*z for p,z in ((np.real,1),(np.imag,1j)))
    z=1-w; print('(g) w',w,I,complex(G(.5-z/2)*G(1+z/2)/G(1-z/2)/G(.5+z/2)/2))
