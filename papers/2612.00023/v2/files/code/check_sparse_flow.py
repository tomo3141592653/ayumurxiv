"""Converse of the uniqueness theorem: the flow d_t v = (1/2 pi i) int_{Re z=2} H(-z) 4z R_z' dz, solved for L={1,4}, d=1, up to t=20.
log F_t(k)/F_0(k) is compared with t H(k), k=l+1/2; 2 beta gamma (coefficient of e^{-x/2} in rho) should vanish.
Riccati steps on a grid with constant potential per cell; the errors are those of the grid."""
import numpy as np
L=[1,4]
E=np.array([.5]+[l+.5 for l in L])
def H(k):
    k=np.asarray(k,complex)
    r=np.exp(-np.sqrt(k+4))
    for e in E: r=r*(e-k)/(e+k+6)
    return r
u=np.linspace(-8.5,8.5,301);z=2+1j*np.sinh(u);w=np.cosh(u)*(u[1]-u[0])/(2*np.pi)   # dz/(2 pi i)
W=w*H(-z)*4*z
print("int H(-z)4z dz/(2pi i) =",W.sum())
for k in(.7,1.5,2.5,4.5):print(k,"contour",(w*H(-z)/(k+z)).sum().real,"H",H(k).real)
def grid(r,hm):
    x=[1e-5]
    while x[-1]<14: x.append(x[-1]+min(hm,(r-1)*x[-1]))
    return np.array(x)
x=grid(1.0075,.005);h=np.diff(x);xm=(x[1:]+x[:-1])/2
V0=-1/(4*np.sinh(xm)**2)
def fw(p,q,t):return q*(p+q*t)/(q+p*t)
def bw(m,q,t):return q*(m-q*t)/(q-m*t)
def rhs(v):
    V=V0+v;n=len(h)
    P=np.empty((n,len(z)),complex);M=P.copy()
    p=np.full(len(z),1/(2*x[0]),complex);m=-np.sqrt(z*z+V[-1])
    for i in range(n):
        q=np.sqrt(z*z+V[i]);t=np.tanh(q*h[i]/2);P[i]=fw(p,q,t);p=fw(P[i],q,t)
    for i in range(n-1,-1,-1):
        q=np.sqrt(z*z+V[i]);t=np.tanh(q*h[i]/2);M[i]=bw(m,q,t);m=bw(M[i],q,t)
    R1=(P+M)/(P-M)
    return ((R1+np.log(xm)[:,None])@W)
def logphi(v,k):
    p=1/(2*x[0]);s=0;V=V0+v;out=[]
    for i in range(len(h)):
        q=np.sqrt(complex(k*k+V[i]));a=q*h[i]
        s+=np.log(np.cosh(a)+p/q*np.sinh(a)).real;p=fw(p,q,np.tanh(a)).real;out.append(s)
    return np.array(out),p
for T in(20.,):
    v=np.zeros(len(h));N=3;dt=T/N;im=0
    for _ in range(N):
        k1=rhs(v);im=max(im,abs(k1.imag).max());k1=k1.real;k2=rhs(v+dt/2*k1).real;k3=rhs(v+dt/2*k2).real;k4=rhs(v+dt*k3).real
        v=v+dt/6*(k1+2*k2+2*k3+k4)
    print("t",T,"max|v|",abs(v).max(),"sup e^{1.5x}|v|, x<10",(np.exp(1.5*xm)*abs(v))[xm<10].max(),"imag",im)
    for i in(0,100,200,300):print("  v(%.4g)=%.6g"%(xm[i],v[i]))
    for l in range(0,8):
        a=logphi(v,l+.5)[0][-1]-logphi(0*v,l+.5)[0][-1]
        print("  l",l,"log F ratio %.7f"%a,"tH %.7f"%(T*H(l+.5).real),"inL" if l in L else "")
    # profile, d=1
    lp,_=logphi(v,.5); l0,_=logphi(0*v,.5)
    X=x[1:]; rho2=.5*np.sinh(X)*np.exp(2*(lp-l0)); s=1+np.concatenate([[0],np.cumsum((rho2[1:]+rho2[:-1])/2*np.diff(X))])
    b2=.25; rho2=rho2*np.exp(-2*(lp-l0)[-1]);s=1+np.concatenate([[0],np.cumsum((rho2[1:]+rho2[:-1])/2*np.diff(X))]);tg=rho2-b2*np.exp(X)   # -> 2 beta gamma
    i=np.searchsorted(X,7);g2=tg[i];print("  2 beta gamma",g2, "min rho2 ratio",np.exp(2*(lp-l0)).min())
    for xx in(4,6,8):
        i=np.searchsorted(X,xx);y=s[i]-g2*np.log(s[i]);D=rho2[i]**2
        print("  x",xx,"(D/s^2-1)s",(D/s[i]**2-1)*s[i],"(f-1)y",(D/y**2-1)*y)
