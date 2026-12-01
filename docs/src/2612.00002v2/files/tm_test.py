import numpy as np, time, miepython
from tm_core import cross_sections
r=15.; lam=550.; m=1.95+0.79j
t=time.time(); ca,cs,g=cross_sections(np.zeros((1,3)), r, m, lam, lmax=3, ndir=1)
qe,qs,qb,gm=miepython.mie(1.95-0.79j, 2*np.pi*r/lam); A=np.pi*r*r
print("1粒 smuthi Cabs",ca,"Csca",cs,"g",g," mie Cabs",(qe-qs)*A,"Csca",qs*A,"g",gm, round(time.time()-t,1),"s")
r=150.; t=time.time(); ca,cs,g=cross_sections(np.zeros((1,3)), r, m, lam, lmax=10, ndir=1)
qe,qs,qb,gm=miepython.mie(1.95-0.79j, 2*np.pi*r/lam); A=np.pi*r*r
print("150nm smuthi",ca,cs,g," mie",(qe-qs)*A,qs*A,gm)
