"""Axial gravitational waves, u_** + [w^2 - (l-1)(l+2) f/r^2 - r (1/r)_**] u = 0 (matter without axial perturbation).
(1) Schwarzschild: a_l = (2l)!/((l-2)!(l+2)!).  (2) The metrics r~ = r q^(-1/2), f~ = f q, sig = 1/r,
q = 1 + C sig(1-sig)(1-3sig/2)/(2(1+C P)), P = ((1-3sig/2)^3+1/8)/4.5, C > -4, have the same a_l for all l >= 2 and the
same r^2 f as a function of x (same scalar amplitudes).  (3) threshold: Gamma/w^(2l+2) -> 4/((2l+1)!! a_l)^2.
v = r u/R: (w2 v_x)_x = (l-1)(l+2) w2 v, w2 = sqrt(f)/r^3, dx = -dsig/(sig sqrt(1-sig))."""
import numpy as np
from math import comb, prod
from scipy.integrate import solve_ivp
def q(s,C): return 1+C*s*(1-s)*(1-1.5*s)/(2*(1+C*((1-1.5*s)**3+.125)/4.5))
# sig = 1-z^2, dx = 2 dz/(1-z^2); w2 = sig^3 z q^2
def amp(l,C,ze=1-1e-5):
    m=(l-1)*(l+2); z0=1e-5
    F=lambda t,Y:(lambda z:(lambda s,W:[Y[1]/W*2, m*W*Y[0]*2])(1-z*z,(1-z*z)**3*z*q(1-z*z,C)**2))(np.tanh(t))   # t=artanh z, x=2t
    out=[]
    for S in (2e-5,1e-5):
        ze=np.sqrt(1-S); r=solve_ivp(F,(z0,np.arctanh(ze)),[1+m*z0**2,2*m*z0*z0/2*q(1,C)**2],method='DOP853',rtol=1e-12,atol=1e-14)
        out.append(r.y[0,-1]*S**(l+2))    # v = r u ~ a r^(l+2), r~/r -> 1
    return 2*out[1]-out[0]
if __name__=='__main__':
    print('Schwarzschild'); 
    for l in (2,3,4): print(l,amp(l,0.),comb(2*l,l-2))
    for C in (-2.,3.,20.):
        s=np.linspace(1e-6,1,20001); r=1/s/np.sqrt(q(s,C)); print('C',C,'q range',q(s,C).min(),q(s,C).max(),'r~ monotone',bool((np.diff(r)<0).all()),
          'ratios',[amp(l,C)/comb(2*l,l-2)-1 for l in (2,3,4)])
        h=(1-s)*s*s*q(s,C)**2; print('   max f/r^2 *27/4:',h.max()*6.75)
    # finite frequency, general potential via r*(sig): use t grid, d/dr* = sqrt(h) d/dx
    dd=lambda n:prod(range(2*n+1,0,-2))
    def gam(l,C,w):
        m=(l-1)*(l+2)
        # y1=v, y2=w2 v_x ; r*-frequency term: (w2 v_x)_x = (m - w^2/h) w2 v ; factor e^{-i w r*}: v=e^{-iwr*}G, p=w2 G_x
        # => p_x = m w2 G + 2 i w p/sqrt(h) + i w G (w2/sqrt h)_x ; w2/sqrt h = 1/r~^2
        def par(s): 
            Q=q(s,C); return s*s*np.sqrt(1-s)*s*Q*Q, s*np.sqrt(1-s)*Q, s*s*Q
        def F(sg,Y):
            s=np.exp(-sg); W,H,B=par(s); e=1e-5*s*(1-s)
            dB=(par(s+e)[2]-par(s-e)[2])/(2*e)*(-s*np.sqrt(1-s)); j=1/np.sqrt(1-s)   # dx = j d(-log s)
            return [j*Y[1]/W, j*(m*W*Y[0]+2j*w*Y[1]/H+1j*w*Y[0]*dB)]
        s0=1-1e-6; W,H,B=par(s0); e=1e-5; Bz=(par(1.)[2]-par(1-e)[2])/e
        # near the horizon x=2z, z=sqrt(1-s), W=z,H=z : G=1+a z^2 -> p=z a z ; p_x = a z = m z +2iw a z + iwz(-Bz)... 
        a=(m-1j*w*(-Bz))/(1-2j*w); z=1e-3
        Y0=np.array([1+a*z*z,a*z*z],complex); X=np.log(200/w)
        r=solve_ivp(F,(-np.log(s0),X),Y0,method='DOP853',rtol=1e-10,atol=1e-13); G,p=r.y[:,-1]; s=np.exp(-X); W,H,B=par(s)
        u=G*np.sqrt(B); ur=H*(p/W)*np.sqrt(B)-1j*w*u     # u = v/r~ (1/r~ derivative O(s^2), negligible)
        ur+=G*H*(-s*np.sqrt(1-s))*(np.sqrt(par(s*1.0001)[2])-np.sqrt(par(s*.9999)[2]))/(2e-4*s)
        k=np.sqrt(w*w-l*(l+1)*s*s); inc=(u*k+1j*ur)/(2*k); return w/k/abs(inc)**2
    for C in (0.,3.):
        for l in (2,3): print('threshold C',C,'l',l,[gam(l,C,w)/w**(2*l+2)*(dd(l)*comb(2*l,l-2))**2/4 for w in (.04,.02,.01)])
