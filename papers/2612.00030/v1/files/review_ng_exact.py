"""査読: 直角三角形1枚の式。n=2 は D=log[b(b+2)/(b+1)^2]、一般の n は (s,c) の式で。"""
import numpy as np
from scipy.special import kve,gammaln
from scipy.integrate import quad
J=lambda n,c:2*(2*np.pi/c)**((n-1)/2)*kve((n+1)/2,c)   # e^c * int d^n u exp(-c sqrt(1+u^2))
for n in (1,2,3,6):
    for b in (.1,1,10):
        om=2*np.pi**(n/2)/np.exp(gammaln(n/2))
        q=sum(quad(lambda r:om*r**(n-1)*np.sqrt(1+r*r)*J(n,b*np.sqrt(1+r*r))*np.exp(-b*(np.sqrt(1+r*r)-1)),l,h,epsabs=0)[0] for l,h in ((0,3/b**.5),(3/b**.5,60/b+3/b**.5)))
        print(n,b,'D=',np.log(q/J(n,b)**2), 'n=2 の式' if n==2 else '',np.log(b*(b+2)/(b+1)**2) if n==2 else '')
