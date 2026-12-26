"""Lemma T と Theorem linpow の証明の評価の検算（約10秒。査読した Claude が書いたもの）。
A: U=T-sin t の微分の評価と対数の係数  B: k^{1/Q}||T-Pi||_Q（Q=1,2、補正 B 込み。x>=k^{-1/2} だけ）  C: omega(x)=int mu T_x ds"""
import numpy as np
from scipy.special import ellipk,ellipe
pi=np.pi
def Psi(r):
    r=np.asarray(r,float); return np.where(r<1,r*ellipk(np.minimum(r,1-1e-16)**2),ellipk(1/np.maximum(r,1+1e-16)**2))/pi
def dPsi(r):   # K(1/r) の側は k=1/r で書く
    r=np.asarray(r,float)
    a=np.where(r<1,ellipe(np.minimum(r,1)**2)/(1-r**2),0)   # (rK)'=E/(1-r^2)
    k=1/np.maximum(r,1); b=-(ellipe(k*k)/(1-k*k+1e-300)-ellipk(k*k))*k  # d/dr K(1/r)=-(E/(1-k^2)-K)/k *k^2
    return np.where(r<1,a,b)/pi
def build(x,t):
    X=np.sinh(x); S=np.cos(t)**2/(2*np.sin(t)); c=np.sqrt(1+S*S)
    g=np.unique(np.r_[0,np.geomspace(1e-9,1e9,120001),X*(1+np.r_[-np.geomspace(1e-11,.5,8000),np.geomspace(1e-11,1,8000)]),S])
    p=Psi(g/X)*(1+g*g)**-1.5
    d=(p[1:]+p[:-1])/2*np.diff(g); J=np.r_[np.cumsum(d[::-1])[::-1],0]
    j=J[np.searchsorted(g,S)]; r=S/X
    T=np.sin(t)+2*np.cosh(x)*(S*j-Psi(r)/c)
    US=2*np.cosh(x)*(j-dPsi(r)/(X*c))
    return X,S,c,T,US
# (A) sup delta|U_t|, sup |U-log/pi|, delta^2|U_tt| (numeric derivative of analytic U_t)
for x in (.01,.05,.3,.6,.88,1.5,3,6,9):
    t0=np.arcsin(np.exp(-x)); l0=min(t0,pi/2-t0)
    rel=np.geomspace(1e-5,1,400)
    t=np.unique(np.r_[t0*(1-rel[:-1]),t0+(pi/2-t0)*rel[:-1],t0+np.minimum(t0*np.geomspace(1e-4,1e4,400),(pi/2-t0)*.999)]); t=t[(t>1e-3*t0)&(np.abs(t-t0)>1e-5*l0)]
    e=1e-4*np.abs(t-t0); X,S,c,T,US=build(x,t); de=np.abs(t-t0); Ut=-US*c/np.tan(t)
    f=lambda q:(lambda a:-a[4]*a[2]/np.tan(q))(build(x,q)); Utt=(f(t+e)-f(t-e))/(2*e)
    U=T-np.sin(t); n=de<=l0/2
    print('x',x,'d|Ut|',(de*abs(Ut)).max().round(3),'d2|Utt|',(de**2*abs(Utt)).max().round(3),'|U-log|',abs(U-np.log(abs(1-S/X))/pi)[n].max().round(3),'|U|far',abs(U)[~n].max().round(3))
# (B) k^{1/Q}||T-Pi||_Q including correction B
n=2**17; tt=(np.arange(n)+.5)*2*pi/n; m4=n//4; u=np.arange(n)*2*pi/n
for x in (.1,1,3,5,7,9):
    T=build(x,tt[:m4])[3]; F=np.r_[T,T[::-1]]; F=np.r_[F,-F]; out=[]
    for k in (16,64,256,1024,4096):
        if x<k**-.5: out.append(None); continue
        J=np.r_[1.,(np.sin(k*u[1:]/2)/(k*np.sin(u[1:]/2)))**6]; J/=J.sum()
        fr=np.fft.fftfreq(n,1/n); Fh=np.fft.fft(F)*np.fft.fft(J).real
        # second derivative at pi/2
        ph=np.exp(1j*fr*(pi/2-tt[0])); d2=lambda H:(H*ph*-(fr**2)).sum().real/n
        Jh=np.fft.fft(J).real*n/(2*pi); Bh=Jh*(np.exp(-1j*fr*(pi/2-tt[0]))-np.exp(1j*fr*(pi/2+tt[0])))
        b=-d2(Fh)/d2(Bh); Pi=np.fft.ifft(Fh+b*Bh).real; D=F-Pi
        out.append((round(k*abs(D).sum()*2*pi/n,2),round(k**.5*np.sqrt((D**2).sum()*2*pi/n),2),round(b*k,2)))
    print('B x',x,out)
# (C) omega(x)=int mu T_x ds with q=x^2 e^{-2x}(1-1.7x); mu by symmetric pv in log X
q=lambda x:x**2*np.exp(-2*x)*(1-1.7*x); dq=lambda x:np.exp(-2*x)*(2*x-5.1*x**2-2*x**2+3.4*x**3)
from scipy.interpolate import CubicSpline
xg=np.linspace(0,40,400001); qg=q(xg); Yg=CubicSpline(xg,qg).antiderivative()
om=lambda x:-(q(x)+Yg(x)/np.tanh(x))/4
om1=lambda x:-(dq(x)+q(x)/np.tanh(x)-Yg(x)/np.sinh(x)**2)/4
h=.004; v=(np.arange(6000)+.5)*h
def mu(S):
    X1=S*np.exp(v); X2=S*np.exp(-v); g=lambda X:np.where(X>1e-4,om1(np.minimum(np.arcsinh(np.maximum(X,1e-4)),40)),0)
    return ((g(X1)*dPsi(np.exp(-v))+g(X2)*dPsi(np.exp(v)))*h).sum()
for x in (.5,1.5,3.):
    # s = 2x -/+ graded
    w,W=np.polynomial.legendre.leggauss(200); y=(w+1)/2; tot=0
    for A,B,sgn in ((0,2*x,-1),(2*x,2*x+30,1)):
        s=B-(B-A)*y**3 if sgn<0 else A+(B-A)*y**3; Tt=build(x,np.arcsin(np.exp(-s/2)))[3]
        tot+=(W/2*3*y*y*(B-A)*np.array([mu(np.sinh(a/2)) for a in s])*Tt).sum()
    print('C x',x,tot,om(x))
