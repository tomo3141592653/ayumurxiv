"""束縛状態（F の零点 kappa=k）のある背景での線形化した安定性を L^2 で測る。使い方: l2_bound_state.py k 区間数 X L
背景: V=V0-2(log W)'', W=W(phi0(b),psi0(-k)), b=1。D と V: sqrt D=(d/2)phi(1/2)^2, c=-log((d/2)F(1/2)^2)。
格子は x~i^2（次数 N の多項式は x=0 の端で 1/N^2 の細かさを見る。粗いと N=64 で値が潰れる）。||dV e^x||_{L2}^2+(dlog d)^2<=1 の下で A_1..A_N を変えない dV がつくる
|dlog sqrt D(x0)| の最大 = 目的のベクトルを N 本の条件と直交化した残りの長さ。高精度の射影だけで求まる（線形計画の許容誤差が入らない）。"""
import sys, numpy as np, mpmath as mp
L=int(sys.argv[4]); DP=int(50+1.7*L); mp.mp.dps=DP; mpf=mp.mpf
k=mpf(sys.argv[1]); b=mpf(1)
n=int(sys.argv[2]); X=float(sys.argv[3]); e=X*np.linspace(0,1,n+1)**2; gx=np.array([-1,1])/np.sqrt(3)
def PQ(nu,z):     # P,Q とその z 微分（非整数の次数）
    Pf=lambda v:mp.hyp2f1(-v,v+1,1,(1-z)/2); Qf=lambda v:mp.sqrt(mp.pi)*mp.gamma(v+1)/mp.gamma(v+1.5)/(2*z)**(v+1)*mp.hyp2f1(v/2+1,(v+1)/2,v+mpf(3)/2,1/z**2)
    P,Q,P1,Q1=Pf(nu),Qf(nu),Pf(nu+1),Qf(nu+1); c=(nu+1)/(z*z-1); return P,Q,c*(P1-z*P),c*(Q1-z*Q)
def funcs(x):     # n=0..L の R_n と、K=1/2 の ph^2, ps/ph（比例定数は R と合わせる）
    x=mpf(x); z=mp.cosh(x); s=mp.sinh(x); V0=-1/(4*s*s); r=mp.sqrt(s); ct=z/s/2
    P=[mpf(1),z]; Q=[mpf(0)]*(L+1)
    for l in range(1,L): P.append(((2*l+1)*z*P[l]-l*P[l-1])/(l+1))
    for l in (L,L-1): Q[l]=mp.sqrt(mp.pi)*mp.gamma(l+1)/mp.gamma(l+mpf(3)/2)/(2*z)**(l+1)*mp.hyp2f1(mpf(l)/2+1,mpf(l+1)/2,l+mpf(3)/2,1/z**2)
    for l in range(L-1,0,-1): Q[l-1]=((2*l+1)*z*Q[l]-(l+1)*Q[l+1])/l   # 逆向きの漸化式（安定）
    if k>0:
        a=PQ(b-mpf(1)/2,z); q=PQ(-k-mpf(1)/2,z); u=r*a[0]; u1=r*(a[2]*s+ct*a[0]); v=r*q[1]; v1=r*(q[3]*s+ct*q[1]); W=u*v1-u1*v
        c1=(k*k-b*b)*u*v/W; c0=((k*k+V0)*u1*v-(b*b+V0)*u*v1)/W
    o=[]
    for l in range(L+1):
        dP=l*(z*P[l]-P[l-1])/s**2 if l else mpf(0); dQ=l*(z*Q[l]-Q[l-1])/s**2 if l else -1/s**2
        f=r*P[l]; f1=r*(dP*s+ct*P[l]); g=r*Q[l]; g1=r*(dQ*s+ct*Q[l]); K=l+mpf(1)/2
        if k>0:
            f,g=[(K*K+V0+c0)*y-c1*y1 for y,y1 in ((f,f1),(g,g1))]; f=f/((K*K-b*b)*(K*K-k*k))
        o.append(f*g)
        if l==0: h=(f*f,g/f)
    return [+t for t in o],+h[0],+h[1]
nodes=[];wt=[];R=[];a2=[];ra=[]
for i in range(n):
    hh=e[i+1]-e[i]
    for g in gx:
        x=e[i]+(1+g)/2*hh; f,a,q=funcs(x); nodes.append(x); wt.append(mp.sqrt(mpf(hh)/2)*mp.exp(-mpf(x))); R.append(f); a2.append(a); ra.append(q)
J=len(nodes); xs=[.5,1,1.5,2,3,4,5]; obj=[]
for x0 in xs:
    j=min(range(J),key=lambda t:abs(nodes[t]-x0)); obj.append([2*wt[t]*(R[t][0]-a2[t]*ra[j]) if t<j else mpf(0) for t in range(J)]+[mpf(1)])
rows=[]; res={}
for l in range(1,L+1):
    K=l+mpf(1)/2; v=[wt[t]*(R[t][l]-2*K*R[t][0]) for t in range(J)]+[mpf(1)/2-K]
    for _ in (0,1):
        for q in rows: c=mp.fdot(v,q); v=[p-c*t for p,t in zip(v,q)]
    c=mp.sqrt(mp.fdot(v,v)); q=[p/c for p in v]; rows.append(q)
    for m,o in enumerate(obj): c=mp.fdot(o,q); obj[m]=[p-c*t for p,t in zip(o,q)]
    res[l]=np.array([float(mp.sqrt(mp.fdot(o,o))) for o in obj])
print('k',float(k),'n',n,'X',X,'x0',xs); N=4
while N<=L:
    p='' if N==4 else 'べき '+str(np.round(np.log2(res[N//2]/res[N]),2)); print(N,np.round(res[N],5),p); N*=2
