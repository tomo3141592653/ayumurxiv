"""a_l[h] = I^(l+1) l/(l+1) A_l[D[h]], s = I/int_x^inf h^(1/2), D[h]=s_x^2, for metrics with f != g (R=1).
With sigma=int dy/y^2 sqrt(f/g)..: static photon eq in x: (h^(1/2)u_x)_x=l(l+1)h^(1/2)u; scalar: (D phi_s)_s=l(l+1)phi.
Also V_scalar[D] = V - 2D/s^2 + D_s/s, and the coefficient beta_0 and weight of the polynomial U_m = sin t (sin(m't)/(m' sin t))^20."""
import numpy as np
from scipy.integrate import solve_ivp, quad
def run(f,g,name):
    # variable y=1+e^{T}; dx/dy=1/(y sqrt g), h=f/y^2
    hx=lambda y:np.sqrt(f(y))/y
    I=quad(lambda v:2*v*np.sqrt(f(1+v*v)/g(1+v*v))/(1+v*v)**2,0,np.inf,epsabs=1e-13,epsrel=1e-13,limit=400)[0]
    for l in (1,2,3):
        L=l*(l+1); y0=1+1e-7
        d=(f(1+1e-6)/1e-6*g(1+1e-6)/1e-6)**.5
        # state: u, p=h^(1/2)u_x, phi, P=D phi_s, w=1/s
        def rhs(T,Y):
            e=np.exp(T); y=1+e; dx=e/(y*np.sqrt(g(y))); H=hx(y); u,p,ph,P,w=Y
            sx=H/(w*w*I)          # s_x
            return [p/H*dx, L*H*u*dx, P/sx*dx, L*ph*sx*dx, -H/I*dx]
        T0=np.log(1e-7); e=1e-7
        x0=2*np.sqrt(e)/np.sqrt(g(1+1e-6)/1e-6); H0=hx(1+e)
        w0=1-.5*x0*H0/I; u0=1+L*x0*x0/4; p0=L*H0*x0/2; s0=1/w0; sx0=H0*s0*s0/I
        T1=np.log(3e4)
        r=solve_ivp(rhs,(T0,T1),[u0,p0,u0,L*sx0*x0/2,w0],method='DOP853',rtol=1e-12,atol=1e-14)
        u,p,ph,P,w=r.y[:,-1]; Y=1+np.exp(T1)
        ws=quad(lambda v:np.sqrt(f(1/v)/g(1/v)),0,1/Y)[0]/I  # accurate 1/s at the end
        # ratio with first-order tail removed: compare u with exact map u=s phi - P/(l(l+1)) , times const 1
        print(name,'l=%d'%l,'a_l/(I^(l+1) l/(l+1) A_l)-1 = %.1e'%((u/Y**(l+1))/(I**(l+1)*l/(l+1)*ph*ws**l)-1),' map: %.1e'%((ph/ws-P/L)/u-1))
run(lambda y:(1-1/y)*(1+.5/y**2),lambda y:(1-1/y)*(1+.4/y),'A')
run(lambda y:(1-1/y)*(1-.5/y+.3/y**2),lambda y:(1-1/y)*(1+.6/y**2),'B')
for m in (4,8,16,32):
    t=(np.arange(200000)+.5)*np.pi/2/200000; U=np.sin(t)*(np.sin(m*t)/(m*np.sin(t)))**20
    print("m'=%d"%m,'beta_0=1, m^2 int|U|(1+log 1/sin t)dt/(1+log m)=%.4f'%(m*m*np.mean(np.abs(U)*(1-np.log(np.sin(t))))*np.pi/2/(1+np.log(m))))
