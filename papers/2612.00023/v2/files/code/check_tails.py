"""使い方: check_tails.py <l>。同じ D（RN d=0.7）で y(s) の遠方の尾だけが違う組の Gamma の比（eps = omega R）。
alpha: y1=s+a(1-1/s), y2=s       -> (比-1)/eps -> 2 pi a
beta : y1=s+b(1/s-1/s^2), y2=s   -> (比-1)/eps^2 の log(1/eps) に対する傾き -> 8 b/(2l+1)"""
import sys, numpy as np
from scipy.integrate import solve_ivp
d=.7; D=lambda s:(s-1)*(s-1+d); a=.3; b=.4
Y={'0':lambda s:s,'a':lambda s:s+a*(1-1/s),'b':lambda s:s+b*(1/s-1/s**2)}
def Ain2(l,e,y):
    L=l*(l+1); t0=1e-8
    def f(X,q):
        t=np.exp(X); s=1+t; DD=D(s); return [t*q[1]/DD, t*(L-e*e*y(s)**4/DD)*q[0]]
    S=300/e; q=np.array([1.,-1j*e*y(1.)**2],complex); X0=np.log(t0)
    for X1 in (np.log(.5),np.log(4.),np.log(S)):
        q=solve_ivp(f,(X0,X1),q,method='DOP853',rtol=1e-12,atol=1e-17).y[:,-1]; X0=X1
    s=1+S; h=1e-3*s; yy=y(s); dy=(y(s+h)-y(s-h))/(2*h); u=yy*q[0]; du=D(s)/yy**2*(yy*q[1]/D(s)+dy*q[0])
    k=np.sqrt(e*e-L*D(s)/yy**4); return abs((u+1j*du/k)/2)**2*k/e
if __name__=='__main__':
    l=int(sys.argv[1]); E=[.02,.01,.005,.0025]; A={k:[Ain2(l,e,Y[k]) for e in E] for k in Y}
    ra=[(A['0'][i]/A['a'][i]-1)/e for i,e in enumerate(E)]; rb=[(A['0'][i]/A['b'][i]-1)/e**2 for i,e in enumerate(E)]
    print('l',l,'alpha',np.round(ra,4),'外挿',round(2*ra[-1]-ra[-2],4),'予測',round(2*np.pi*a,4))
    print('l',l,'beta 傾き',np.round(np.diff(rb)/np.log(2),4),'予測',round(8*b/(2*l+1),4))
