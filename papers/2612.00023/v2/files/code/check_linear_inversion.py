"""線形化の逆変換の検算。z=cosh x, q=h/(z^2-1), Y=int_0^x q, C(k)=-int h P'Q' dz (P,Q の次数 k-1/2)。
g(x) = -2 int_0^oo tau tanh(pi tau) P(x)^2 Re C(i tau)/(tau^2+1/4) dtau
sinh(x) Y(x) = -2 sinh^2 g + 4 int_0^x sinh cosh g
C(k) = (k/2) int q + O(1)"""
import numpy as np
th=(np.arange(400)+.5)*np.pi/400                     # P: 周期関数の中点則
t=np.linspace(0,90,6001); wt=np.full(t.size,t[1]); wt[0]/=2   # Q: 台形則
gx,gw=np.polynomial.legendre.leggauss(16)
def panels(e):
    e=np.asarray(e); m=(e[1:]+e[:-1])/2; r=(e[1:]-e[:-1])/2
    return (m[:,None]+r[:,None]*gx).ravel(),(r[:,None]*gw).ravel()
def P(x,k):                                          # P と dP/dx
    b=np.cosh(x)[:,None]+np.sinh(x)[:,None]*np.cos(th); db=np.sinh(x)[:,None]+np.cosh(x)[:,None]*np.cos(th)
    e=b**(k-.5); return e.mean(1),((k-.5)*e/b*db).mean(1)
def Q(x,k):
    c=np.cosh(t); o=[]
    for xi in x:
        b=np.cosh(xi)+np.sinh(xi)*c; db=np.sinh(xi)+np.cosh(xi)*c
        e=b**(-k-.5); o.append((wt@e,wt@((-k-.5)*e/b*db)))
    return np.array(o).T
H=[lambda z:(z-1)**2/z**3, lambda z:(z-1)**2*(z-3)/z**4]   # 一定符号と、符号が変わるもの
X,W=panels(np.r_[1e-7,1e-3,.02,.1,np.arange(.3,16,.35)])
q=[h(np.cosh(X))/np.sinh(X)**2 for h in H]
def C(k):
    p,dp=P(X,k); r,dr=Q(X,k); N=-np.sinh(X)*dp*dr
    return np.array([W@(a*N) for a in q])
if __name__=='__main__':
    I=np.array([W@a for a in q])
    for k in (1.5,5.5,20.5,10j,30j): print('C-(k/2)int q, k =',k,np.round(C(k)-k/2*I,6))
    T,WT=panels([0,.5,1.5,3,5,8,13,20,32]); RC=np.array([C(1j*s).real for s in T])
    def g(x):
        p=np.array([P(x,1j*s)[0].real for s in T]); return -2*((WT*T*np.tanh(np.pi*T)/(T*T+.25))[:,None]*RC).T@(p*p)
    for x in (.5,1.,2.,3.5):
        u,w=panels(np.linspace(0,x,5)); sh,ch=np.sinh(u),np.cosh(u)
        Y=(-2*np.sinh(x)**2*g(np.array([x]))[:,0]+4*(g(u)@(w*sh*ch)))/np.sinh(x)
        ex=[w@(h(ch)/sh**2) for h in H]
        print('x =',x,' 逆変換',Y,' 直接',np.array(ex))
