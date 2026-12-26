"""(box - xi Ric) phi = 0。Omega: 静的・球対称・正則な解 (D Om')' = xi y^2 Ric Om, Om(1)=1。
(1) phi=Om psi で psi は gh=Om^2 g 上の最小結合の場。ここでは Om(1)=1 で解き Om_inf で割る。論文の正規化（Om(oo)=1）では sh=1+int Om^2 ds/Om(1), Dh=Om^4 D/Om(1)^2, Rh=R Om(1)
    命題1の形: Gamma -> 4(w Rh)^(2l+2)/((2l+1)!!^2 A_l[Dh]^2) も確かめる
(2) 逆向き: sigma=1/Om は gh の上の線形の式 (6xi-1) box_h sigma = xi Ric_h sigma を満たす
(3) 有限の周波数の吸収確率が一致。例は GHS のディラトンの穴（D=t(t+d), y^2=(t+1/d)(t+d), R=1）"""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
s,xi=sp.symbols('s xi'); 
def ricci(N2,B2,Y):   # -N2 dt^2 + B2 ds^2 + Y^2 dOmega
    N=sp.sqrt(N2);B=sp.sqrt(B2); lap=lambda F: sp.diff(N*Y**2/B*sp.diff(F,s),s)/(N*B*Y**2)
    G=lambda F: sp.diff(F,s)/B
    return -2*sp.diff(G(N),s)/(N*B)-4*G(N)*G(Y)/(N*Y)-4*sp.diff(G(Y),s)/(B*Y)-2*G(Y)**2/Y**2+2/Y**2, lap
D=sp.Function('D')(s);y=sp.Function('y')(s);O=sp.Function('O')(s)
R,lap=ricci(D/y**2,y**2/D,y)
Rh,laph=ricci(D*O**2/y**2,y**2*O**2/D,y*O)
e=(6*xi-1)*laph(1/O)-xi*Rh/O
O2=(xi*y**2*R*O-sp.diff(D,s)*sp.diff(O,s))/D
rng=np.random.default_rng(1)
def val(ex):
    ex=ex.doit().subs(sp.Derivative(O,(s,2)),O2.doit()); at={}
    for F in(D,y,O):
        for k in(3,2,1): at[sp.Derivative(F,(s,k)) if k>1 else sp.Derivative(F,s)]=rng.uniform(.5,2)
    ex=ex.subs(at).subs({D:1.3,y:1.7,O:.8,xi:.23}); return complex(sp.N(ex))
print('(2) 残り', abs(val(e)))
d=.4; yy=sp.sqrt((s-1+1/sp.Rational(5,2)**-1*1)*(s-1+sp.Rational(2,5))); DD=(s-1)*(s-1+sp.Rational(2,5))
Rs,_=ricci(DD/yy**2,yy**2/DD,yy); S=sp.lambdify(s,sp.simplify(yy**2*Rs)); Y=sp.lambdify(s,yy); Yp=sp.lambdify(s,sp.diff(yy,s))
print('y(1)=',Y(1.),' y^2 Ric at horizon, s=2:',S(1.+1e-9),S(2.))
Df=lambda t:t*(t+d); t0=1e-9
for x in(-.1,1/6,1.):
  for l in(0,1,2):
    L=l*(l+1); X=1e7
    # v=(phi,P,Om,Q,sh-1, psi,Ph)   Ph=Dh dpsi/dsh = D Om^2 psi'
    def F(z,v):
        t=np.exp(z);D_=Df(t);sg=x*S(1+t); return [t*a for a in(v[1]/D_,(L+sg)*v[0],v[3]/D_,sg*v[2],v[2]**2,v[6]/(D_*v[2]**2),L*v[2]**2*v[5])]
    v=solve_ivp(F,(np.log(t0),np.log(X)),[1,(L+x*S(1+t0))*t0,1,x*S(1+t0)*t0,t0,1,L*t0],rtol=1e-10,atol=1e-14,method='DOP853').y[:,-1]
    A=v[0]/X**l; Ah=v[5]/v[4]**l; Oi=v[2]
    w=.05
    def gam(coupled):
        def f(z,u):
            t=np.exp(z);D_=Df(t);Om=u[2].real;y4=Y(1+t)**4;sg=x*S(1+t)
            o=[u[3]/D_,sg*u[2]]
            if coupled: return [t*a for a in(u[1]/D_,(L+sg-w*w*y4/D_)*u[0],*o)]
            return [t*a for a in(u[1]/(D_*Om**2),(L*Om**2-w*w*y4*Om**2/D_)*u[0],*o)]
        T=1e4; u=solve_ivp(f,(np.log(t0),np.log(T)),[1+0j,-1j*w,1,x*S(1+t0)*t0],rtol=1e-9,atol=1e-13,method='DOP853').y[:,-1]
        yT=Y(1+T);rr=Df(T)/yT**2;Om=u[2].real
        if coupled: a=yT*u[0]; da=rr*(Yp(1+T)*u[0]+yT*u[1]/Df(T)); return 1/abs((a+1j*da/w)/2)**2
        g=yT*Om; dg=Yp(1+T)*Om+yT*u[3].real/Df(T); a=g*u[0]; da=rr*(dg*u[0]+g*u[1]/(Df(T)*Om**2)); return 1/abs((a+1j*da/w)/2)**2
    # 論文の正規化で A_l[Dh] を別に解いて、もとの A_l と比べる: 4 Rh^(2l+2)/Ah^2 = 4/A^2
    c=1/Oi
    def F2(z,v):
        t=np.exp(z);D_=Df(t);Om=c*v[0];Dh=Om**4*D_/c**2;ds=Om**2/c
        return [t*a for a in(v[1]/D_,x*S(1+t)*v[0],ds,ds*v[4]/Dh,ds*L*v[3])]
    q=solve_ivp(F2,(np.log(t0),np.log(X)),[1,x*S(1+t0)*t0,t0*c,1,L*t0*c],rtol=1e-10,atol=1e-14,method='DOP853').y[:,-1]
    Ac=q[3]/(1+q[2])**l; print('  命題1の形の比 (Rh^(2l+2)/Ah^2)/(1/A^2) =',(c**(2*l+2)/Ac**2)*A**2)
    G1,G2=gam(1),gam(0); print(f'xi={x:.3f} l={l} Om_inf={Oi:.5f} A={A:.6f} Om^(2l+1)Ah={Oi**(2*l+1)*Ah:.6f}  Gamma {G1:.8e} {G2:.8e}')
