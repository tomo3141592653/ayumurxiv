"""Metrics with the axial amplitudes of Schwarzschild (R=1), l=2,3,4, computed from f,g,r themselves (sig=1/r of Schwarzschild).
A: r~=r q^(-1/2), f~=f q (same scalar data).  B: conformal, Omega=1-gam sig^3 and Omega=1/q (same photon data).
C: f~=g~, r~^(-3)=sig^3+(3C/4)sig^4(1-sig)^2/(1+C P).
The equation solved is (rho^2 v')'=(l-1)(l+2) h rho^2 v, '=d/dr*, rho=1/r~, h=f~/r~^2, v=r~u/R; a_l=lim u r~^(-l-1)."""
import numpy as np
from math import comb
from scipy.integrate import solve_ivp
P=lambda s,C:1+C*((1-1.5*s)**3+.125)/4.5
q=lambda s,C:1+C*s*(1-s)*(1-1.5*s)/(2*P(s,C))
S=lambda s:1/s
def fam(k,C):   # returns r~(s), f~(s), g~(s) ; g~ from dr*=dr~/sqrt(f~ g~)
    if k=='A': r=lambda s:q(s,C)**-.5/s; f=lambda s:(1-s)*q(s,C)
    if k=='Bg': r=lambda s:(1-C*s**3)/s; f=lambda s:(1-s)*(1-C*s**3)**2
    if k=='Bq': r=lambda s:1/(s*q(s,C)); f=lambda s:(1-s)/q(s,C)**2
    if k=='C': r=lambda s:(s**3+.75*C*s**4*(1-s)**2/P(s,C))**(-1/3); f=lambda s:s**6*(1-s)*q(s,C)**4*r(s)**6
    return r,f
def amp(k,C,l):
    r,f=fam(k,C); m=(l-1)*(l+2); R=r(1.)
    # x-derivative: d/dx=-s sqrt(1-s) d/ds for A,Bg,Bq,C alike (x is common); weight sqrt(f)/r^3
    def F(t,Y): z=np.tanh(t); s=1-z*z; W=np.sqrt(f(s))/r(s)**3; return [2*Y[1]/W,2*m*W*Y[0]]
    o=[]
    for e in (4e-5,2e-5):
        z0=1e-5; s0=1-z0*z0; W=np.sqrt(f(s0))/r(s0)**3
        Y=solve_ivp(F,(z0,np.arctanh(np.sqrt(1-e))),[1+m*z0*z0,m*z0*W],method='DOP853',rtol=1e-12,atol=1e-15).y[0,-1]
        o.append(Y*R*r(e)**(-l-2))
    return 2*o[1]-o[0]
def geom(k,C):
    r,f=fam(k,C); s=np.linspace(1e-4,1-1e-7,40001); rr,ff=r(s),f(s); dr=np.gradient(rr,s)
    x_s=-1/(s*np.sqrt(1-s)); g=(dr/x_s/rr)**2; i=slice(2000,-5)
    # C: g should equal f; min of dr~/dr
    return 'R=%.6f min dr~/dr=%.3f  max|g/f-1|=%.1e  max h/h_S-1=%.4f'%(r(1.),(-dr*s*s)[i].min(),abs(g/ff-1)[i].max(),(ff/rr**2).max()*6.75-1)
for k,Cs in (('A',(-2,3,20)),('Bg',(-.4,.5)),('Bq',(-1,3)),('C',(-2,3,20))):
    for C in Cs: print(k,C,geom(k,C),' a_l/a_l(Schw)-1:',' '.join('%.1e'%(amp(k,C,l)/comb(2*l,l-2)-1) for l in (2,3,4)))
r=lambda s:1/s*(1+.3*s*s)      # control: a conformal factor outside the family
fam0=fam; fam=lambda k,C:(r,lambda s:(1-s)*(s*r(s))**2); print('control Omega=1+0.3 sig^2:',[amp('',0,l)/comb(2*l,l-2)/r(1.)**0-1 for l in (2,3,4)])
