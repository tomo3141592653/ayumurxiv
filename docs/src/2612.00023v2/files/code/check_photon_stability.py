"""Stability for photons. (1) The exact formula photform (the bound state at kappa = 1/2 included through the term P)
for two metrics with f != g and no other zeros of F. (2) F_photon = (kappa-1/2)/(kappa+1/2) F_scalar for f = g.
A metric with a resonance of F on the imaginary axis needs a finer tau grid than the one used here."""
import numpy as np
from math import pi
# metrics f=(1-1/y)*P, g=(1-1/y)*Q ; conformal u-form of the static Maxwell eq.
def m1(y): return 1+.5/y**2, -1/y**3, 1+.4/y
def m2(y): return 1-.5/y+.3/y**2, .5/y**2-.6/y**3, 1+.6/y**2
class Met:
    def __init__(s,fg):
        s.fg=fg; P,_,Q=fg(1.0); s.Q1=Q; s.beta=np.sqrt(P*Q) # d=4 pi T R = sqrt(f'g')
    def w(s,q): # y=1+q^2, regular variable: q_x = y sqrt(g)/(2q)
        y=1+q*q; P,Pp,Q=s.fg(y); return y,P,Pp,Q
    def rhs(s,q,U,p,k2):
        y,P,Pp,Q=s.w(q); qx=np.sqrt(y*Q)/2
        sh=q*np.sqrt(P/y)/y            # sqrt h
        return qx, p/sh, (k2-.25)*sh*U, sh
def run(M,k2,X,n,store):
    # geometric+uniform grid in x: x=x(j) uniform step from x0
    x0=1e-3; xs=np.concatenate([np.geomspace(x0,.1,400)[:-1],np.linspace(.1,X,n)])
    q=np.sqrt(M.Q1)/2*x0*(1); b=M.beta; U=1+(k2-.25)*x0**2/4; p=(k2-.25)*b*x0**2/4; I=b*x0**2/4
    out={}
    st=sorted(store); 
    for a,c in zip(xs[:-1],xs[1:]):
        h=c-a
        k=[];y=(q,U,p,I)
        for ci in (0,.5,.5,1):
            yy=y if not k else tuple(y[i]+ci*h*k[-1][i] for i in range(4))
            k.append(M.rhs(yy[0],yy[1],yy[2],k2))
        q,U,p,I=(y[i]+h/6*(k[0][i]+2*k[1][i]+2*k[2][i]+k[3][i]) for i in range(4))
        for s in st:
            if abs(c-s)<1e-9: 
                yv,P,Pp,Q=M.w(q); sh=q*np.sqrt(P/yv)/yv
                out[s]=dict(U=U.copy(),Ux=p/sh,sh=sh,I=I)
    yv,P,Pp,Q=M.w(q); sh=q*np.sqrt(P/yv)/yv; f=(1-1/yv)*P; fy=P/yv**2+(1-1/yv)*Pp; g=(1-1/yv)*Q
    th=np.sqrt(g)*(yv*fy/(4*f)-.5)
    A=np.sqrt(2/b*sh); phi=A*U; dphi=A*(p/sh+th*U)
    return out,phi,dphi,I*2/b,X
X=24.1;n=9601; pts=[.6,1.1,2.1,4.1]; tau=np.concatenate([(np.arange(400)+.5)*.005, 2+(np.arange(1160)+.5)*.05]); dt=np.r_[np.full(400,.005),np.full(1160,.05)]
kr=np.linspace(.02,.48,47)
def F(kap,phi,dphi): return np.exp(-kap*X)*(dphi+kap*phi)
R={}
for nm,fg in (('1',m1),('2',m2)):
    M=Met(fg); k2=np.r_[-tau**2,.25,kr**2]
    o,ph,dp,N,_=run(M,k2,X,n,pts)
    nt=len(tau); F2=dp[:nt]**2+tau**2*ph[:nt]**2
    Fr=F(kr,ph[nt+1:],dp[nt+1:]); z=[]
    for i in range(len(kr)-1):
        if Fr[i]*Fr[i+1]<0: z.append((kr[i],kr[i+1]))
    zs=[]
    for a,b in z:
        for _ in range(4):
            kk=np.linspace(a,b,33); _,p1,d1,_,_=run(M,kk**2,X,n,[]); v=F(kk,p1,d1); i=np.where(v[:-1]*v[1:]<=0)[0][0]; a,b=kk[i],kk[i+1]
        zs.append(a-v[i]*(b-a)/(v[i+1]-v[i]))
    R[nm]=dict(M=M,o=o,F2=F2,n=N,z=zs); print(nm,'beta',M.beta,'1/n',1/N,'zeros<1/2',zs,'F(1/2)',np.exp(-X/2)*(dp[nt]+.5*ph[nt]),flush=True)
def comp(a,b):
    A,B=R[a],R[b]; ex={'1':[], '2':[]}
    # residue terms sum over zeros of A and B: values of both u's at those kappa
    zz=[('A',z) for z in A['z']]+[('B',z) for z in B['z']]
    extra=[]
    for w,z in zz:
        k2=np.array([z*z]); oa=run(A['M'],k2,X,n,pts)[0]; ob=run(B['M'],k2,X,n,pts)[0]
        # norm n=int phi^2 : use trapezoid via dF: compute numerically
        MM=A['M'] if w=='A' else B['M']; e=1e-4
        kk=np.array([z-e,z+e]);_,p1,d1,_,_=run(MM,kk**2,X,n,[]);v=F(kk,p1,d1); Fp=(v[1]-v[0])/(2*e)
        # f=b phi with b from match at x=4.1? use F(-z) norming formula at X' moderate
        _,pm,dm,_,_=run(MM,k2,12.1,4801,[]); Fm=np.exp(z*12.1)*(dm-z*pm)
        extra.append((w,z,-4*z*z/(Fp*Fm[0]),oa,ob))
    for x in pts:
        a1,b1=A['o'][x],B['o'][x]; ba,bb=A['M'].beta,B['M'].beta
        p1=np.sqrt(2/ba*a1['sh']);p2=np.sqrt(2/bb*b1['sh']); nt=len(tau)
        L=p1*p2*(a1['Ux']*b1['U']+a1['U']*b1['Ux'])[:nt]
        integ=2/pi*np.sum(tau**2/(tau**2+.25)*L*(1/B['F2']-1/A['F2'])*dt)
        res=0
        for w,z,inv,oa,ob in extra:
            u=p1*p2*(oa[x]['Ux']*ob[x]['U']+oa[x]['U']*ob[x]['Ux'])[0]
            res+=(1 if w=='B' else -1)*u*inv/(.25-z*z)
        P=p2/p1*a1['I']*2/ba+p1/p2*b1['I']*2/bb
        new=-(1/B['n']-1/A['n'])*P
        print(a,b,'x',x,'lhs %.6f rhs %.6f | integral %.6f residues %.6f new %.6f'%(p2/p1-p1/p2,integ+res+new,integ,res,new),flush=True)
comp('1','2')
# Fpartner check: f=g=D/s^2, D=(s-1)(s-1+.6)(1+.5/s^2)
def m4(y): return (1-.4/y)*(1+.5/y**2), .4/y**2*(1+.5/y**2)-(1-.4/y)/y**3, (1-.4/y)*(1+.5/y**2)
M=Met(m4); kk=np.array([.1,.3,.45,.7,1.2]); _,p,d,_,_=run(M,kk**2,14.1,5601,[]); Fph=np.exp(-kk*14.1)*(d+kk*p)
class S(Met):
    def rhs(s,q,U,p,k2):
        y,P,Pp,Q=s.w(q); D=y*y*(1-1/y)*P
        return np.sqrt(y*Q)/2, p/np.sqrt(D), (k2-.25)*np.sqrt(D)*U, 0
Mm=S(m4); x0=1e-3
# integrate by hand
xs=np.concatenate([np.geomspace(x0,.1,400)[:-1],np.linspace(.1,14.1,5601)]); q=np.sqrt(Mm.Q1)/2*x0; k2=kk**2; U=1+(k2-.25)*x0**2/4; pp=(k2-.25)*Mm.beta*x0**2/4
for a,c in zip(xs[:-1],xs[1:]):
    h=c-a;k=[]
    for ci in (0,.5,.5,1):
        v=(q,U,pp) if not k else (q+ci*h*k[-1][0],U+ci*h*k[-1][1],pp+ci*h*k[-1][2])
        k.append(Mm.rhs(v[0],v[1],v[2],k2))
    q,U,pp=[z+h/6*(k[0][i]+2*k[1][i]+2*k[2][i]+k[3][i]) for i,z in enumerate((q,U,pp))]
y=1+q*q; P,Pp,Q=m4(y); D=y*y*(1-1/y)*P; Ds=2*D/y+y*y*(P/y**2+(1-1/y)*Pp); A=np.sqrt(2/Mm.beta)*D**.25
ph=A*U; dp=A*(pp/np.sqrt(D)+U*Ds/(4*np.sqrt(D))); Fs=np.exp(-kk*14.1)*(dp+kk*ph)
print('Fph',Fph,'\nrhs',(kk-.5)/(kk+.5)*Fs)
