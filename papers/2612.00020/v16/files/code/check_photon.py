"""Static Maxwell test field: (f u')' = L u/y^2 (prime = d/ds), equivalently (Dt u_sig)_sig = L u, dsig = ds/y^2, Dt = f/y^2.
Checks: (1) the threshold formula at small frequency, (2) invariance under conformal changes of the metric,
(3) the one-parameter (Moebius) family Dt -> Dt/(1+c sig)^4: a_l -> a_l b^(-2l-1), b = 1+c sig_inf,
(5) a_l = l/(l+1) A_l if f = g,
(4) two metrics with the same D = y^2 f (scalar data equal) and different photon data."""
import numpy as np
from math import comb, prod
from scipy.integrate import solve_ivp, quad
def ivp(F,a,b,y,**k): return solve_ivp(F,(a,b),y,method='DOP853',rtol=1e-11,atol=1e-13,**k)
# amplitude from tau -> 0: u ~ a tau^-(l+1); variable q = log(tau) ; Dt given as function of tau in (0,S], horizon tau=S
def amp(Dt,S,l,taue=1e-5):
    L=l*(l+1); h=1e-7*S; d=-(Dt(S-h)-0)/h*-1           # slope of Dt inward
    u0=1+L*h/d; w0=L*h                                # w = Dt*u_sigma
    F=lambda q,z:(lambda t:[-t*z[1]/Dt(t),-t*L*z[0]])(np.exp(q))
    r=ivp(F,np.log(S-h),np.log(taue),[u0,w0]); t=[1e-5]; g=r.y[0,-1]*taue**(l+1); 
    r2=ivp(F,np.log(S-h),np.log(2*taue),[u0,w0]); g2=r2.y[0,-1]*(2*taue)**(l+1)
    return 2*g-g2
print('Schwarzschild a_l, exact (2l)!/((l-1)!(l+1)!):')
for l in (1,2,3): print(l,amp(lambda t:t*t*(1-t),1.,l),comb(2*l,l-1))
# Moebius family
Dt=lambda t:t*t*(1-t)*(1+.8*t*(1-t)); S=1.
print('Moebius family, ratio a_new b^(2l+1)/a:')
for c in (.7,-.4):
    b=1+c*S                      # sigma=S-t, 1+c sigma = b-c t, tnew=t/(b(b-ct)) -> t=b^2 tn/(1+c b tn)
    old=lambda tn:b*b*tn/(1+c*b*tn)
    Dn=lambda tn:Dt(old(tn))/(b-c*old(tn))**4
    print(c,[amp(Dn,S/b,l)*b**(2*l+1)/amp(Dt,S,l) for l in (1,2,3)])
# metrics as functions of s: f,y ; static amplitude and finite-frequency absorption
def amps(f,fp1,y,l,smax=1e5):
    L=l*(l+1); h=1e-7
    F=lambda q,z:(lambda s:[s*z[1]/f(s),s*L*z[0]/y(s)**2])(np.exp(q))
    v=[]
    for X in (smax,smax/2):
        r=ivp(F,np.log(1+h),np.log(X),[1+L*h/fp1/y(1)**2,L*h/y(1)**2]); v.append(r.y[0,-1]/X**(l+1))
    return 2*v[0]-v[1]
def gamma(f,fp1,y,l,w):
    L=l*(l+1); h=1e-6; k=w/fp1
    # u = e^{-i w r*}(1+a (s-1)); integrate g=u e^{i w r*}: f(f g')' -2 i w f g' - L f/y^2 g = 0 -> p=f g': p' = 2 i w p/f + L g/y^2
    a=L/y(1)**2/(fp1-2j*w)
    F=lambda s,z:[z[1]/f(s),2j*w*z[1]/f(s)+L*z[0]/y(s)**2]
    X=300/w+0; r=ivp(F,1+h,X,np.array([1+a*h,a*h*fp1],complex)); g,p=r.y[:,-1]
    # u'_* = p - i w g (up to phase); WKB local wave number
    Q=np.sqrt(w*w-L*f(X)/y(X)**2); up=p-1j*w*g
    inc=(g*Q+1j*up)/(2*Q); return w/Q/abs(inc)**2*1.0
df=lambda n:prod(range(2*n+1,0,-2))
f=lambda s:(s-1)/(s+.3)*(1+.5/s**2); fp1=1.5/1.3; y=lambda s:s+.2*(1-1/s)
print('threshold: Gamma/w^(2l+2) * [(2l+1)!!]^2 a^2/4  (corrections O(w))')
for l in (1,2):
    a=amps(f,fp1,y,l); print(l,a,[gamma(f,fp1,y,l,w)/w**(2*l+2)*df(l)**2*a*a/4 for w in (.02,.01,.005)])
# conformal change g -> Om^2 g : f->Om^2 f, y->Om y, ds->Om^2 ds  : same sigma, same Dt.
Om=lambda s:1+.4/s
sig=lambda s,y:quad(lambda v:1/y(v)**2,s,np.inf,epsabs=1e-13)[0]
print('same D, different y: Schwarzschild-like D=(s-1)(s-1+d), photon a_l for y_RN and y^2=s(s-1+d)/d (GHS)')
for d in (.8,.5,.2):
    rn=[amps(lambda s:(s-1)*(s-1+d)/s**2,d,lambda s:s,l) for l in (1,2,3)]
    # GHS with unit horizon radius and same D: f=(s-1)/(s-1+e) , y^2=(s-1+d)(s-1+e), e*d=1
    e=1/d; gh=[amps(lambda s:(s-1)/(s-1+e),d,lambda s:np.sqrt((s-1+d)*(s-1+e)),l) for l in (1,2,3)]
    print(d,'RN',np.round(rn,6),'GHS',np.round(gh,6),'Gamma ratio GHS/RN',np.round((np.array(rn)/gh)**2,4))
print('f = g: a_l (l+1)/(l A_l) - 1')
F1=lambda s:(1-1/s)*(1+.5/s**2)
def scal(l,X):
    L=l*(l+1); h=1e-7; D=lambda s:s*s*F1(s)
    r=ivp(lambda q,z:(lambda s:[s*z[1]/D(s),s*L*z[0]])(np.exp(q)),np.log(1+h),np.log(X),[1+L*h/1.5,L*h]); return r.y[0,-1]/X**l
for l in (1,2,3): print(l, amps(F1,1.5,lambda s:s,l)*(l+1)/l/(2*scal(l,1e5)-scal(l,5e4))-1)
