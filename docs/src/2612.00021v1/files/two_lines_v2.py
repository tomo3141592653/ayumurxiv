"""two_lines_wide.py の直し版。Z3 では隣り合う +1,-1 が1歩で入れ替わる項（agy の指摘）を入れる。
kind: half=半平面＋島と穴 / rect=長方形 [d/2,..]x[-R,R] に、行 -R の橋で島をつないだ単純ループ（穴の水路は x>d なので最低次に入らない）
モード: check=小さい断面で有限 z の厳密値と比較 / ident=分解の恒等式の検算 / run=広い断面"""
import sys,numpy as np,time
from scipy.special import ive
def gen(H,w,swap,mm=None):
    m=H//2
    def G(v,q):
        Ly=v.shape[0];Y=np.arange(Ly);o=np.zeros_like(v)
        o[1:]+=v[:-1];o[:-1]+=v[1:];o[:,:,1:]+=v[:,:,:-1];o[:,:,:-1]+=v[:,:,1:]
        o[:,1:]+=v[:,:-1];o[:,:-1]+=v[:,1:];o[...,1:]+=v[...,:-1];o[...,:-1]+=v[...,1:]
        if q is not None:
            p=(w**q-1);o[:,m]+=p[:,None,None]*v[:,m-1];o[:,m-1]+=p.conj()[:,None,None]*v[:,m]
            pp=p.conj()[None,None,:];o[...,m]+=pp*v[...,m-1];o[...,m-1]+=pp.conj()*v[...,m]
        if swap:
            h=np.arange(H)[None];a=Y[:-1,None];b=Y[1:,None]
            o[b,h,a,h]+=v[a,h,b,h];o[a,h,b,h]+=v[b,h,a,h]
            y=Y[:,None];lo=np.arange(H-1)[None];up=lo+1;f=np.ones((Ly,H-1),v.dtype)
            if q is not None:f[:,m-1]=w**q
            o[y,lo,y,up]+=f*v[y,up,y,lo];o[y,up,y,lo]+=f.conj()*v[y,lo,y,up]
        o[Y[:,None],np.arange(H)[None],Y[:,None],np.arange(H)[None]]=0;return o
    return G
def ev(G,v,q,Ts):
    X=4*max(Ts);K=int(X+30) if X<60 else int(7*np.sqrt(X)+30)
    co=lambda k:[ive(k,4*T)*(1 if k==0 else 2) for T in Ts]
    a,b=v,G(v,q)/8;out=[x*a+y*b for x,y in zip(co(0),co(1))]
    for k in range(2,K):
        a,b=b,G(b,q)/4-a
        for o,x in zip(out,co(k)):o+=x*b
    return out
def st(Ly,H,c,s,dt=complex):
    m=H//2;v=np.zeros((Ly,H,Ly,H),dt);v[(c,m,c,m-1) if s>0 else (c,m-1,c,m)]=1;return v
def D(N,Ly,H,Ts,l,r,swap,raw=False):
    th=2*np.pi/N;w=np.exp(1j*th);c=Ly//2;G=gen(H,w,swap)
    A=[ev(G,st(Ly,H,c,s),l,Ts) for s in(1,-1)];B=[ev(G,st(Ly,H,c,s),r,Ts) for s in(1,-1)];O=ev(G,st(Ly,H,c,1,float),None,Ts);out=[]
    for t,T in enumerate(Ts):
        K=[[np.vdot(B[j][t],A[i][t]) for i in(0,1)] for j in(0,1)]
        S=lambda qi,qj:sum((K[sj][si]*w**((1-2*si)*qi-(1-2*sj)*qj)).real for si in(0,1) for sj in(0,1))
        d=S(1,1)+S(0,0)-S(1,0)-S(0,1);tot=2*(np.vdot(O[t],O[t])+np.vdot(O[t],O[t].transpose(2,3,0,1)))
        out.append(d*np.exp(8*T) if raw else d/tot)
    return out
mode=sys.argv[1]
if mode=="check":
    from iso_far import far
    for N,Ly,H in((3,2,2),(3,3,2),(4,2,2)):
        e=[]
        for z,d in((.1,10),(.05,20),(.025,40),(.0125,80)):
            (_,s,l),=far(N,Ly,H,z,"free",[d],mar=2);e.append(s*10**(l-(2*d+2)*np.log10(z)))
        z0,z1=[D(N,Ly,H,[1.],np.zeros(Ly,int),np.ones(Ly,int),sw,True)[0] for sw in(False,True)]
        print(f"Z{N} 断面{Ly}x{H} T=1: 厳密/z^(2d+2) d=10,20,40,80:",*["%.3f"%x for x in e],f"| 外挿 {2*e[-1]-e[-2]:.3f} | 2本線 入替なし {z0:.3f} あり {z1:.3f}",flush=True)
elif mode=="ident":
    for N,sw in((3,True),(4,False),(2,False)):
        Ly,H=13,12;Ts=[5.,10.,20.];th=2*np.pi/N;C=np.cos(th);s2=np.sin(th)**2;G=gen(H,1,sw);m=H//2
        P,Q=ev(G,st(Ly,H,6,1,float),None,Ts),ev(G,st(Ly,H,6,-1,float),None,Ts);X=D(N,Ly,H,Ts,np.zeros(Ly,int),np.ones(Ly,int),sw)
        for t in range(3):
            p,n=(P[t]+Q[t])/2,(P[t]-Q[t])/2;pm=lambda f,g:(f*g)[:,m:,:,:m].sum();sa=lambda f:(f*f)[:,m:,:,m:].sum()+(f*f)[:,:m,:,:m].sum()
            Cp,Ap,Cm,Am,x=sa(p),pm(p,p),sa(n),pm(n,n),pm(p,n);t0=Cp+2*Ap
            print(f"Z{N} T={Ts[t]:g}: 直接 {X[t]:+.6f} 恒等式 {(-(1-C)**2*(Cp+2*Ap*C)+s2*(Cm+2*Am*C)+4*(1-C)*s2*x)/t0:+.6f}  C+/(C+ + 2A+)={Cp/t0:.4f}",flush=True)
else:
    N=int(sys.argv[2]);kind=sys.argv[3];Ts=[6.,10,15,20,30]
    for s in sys.argv[4].split(','):
        t=time.time();Ly,H=map(int,s.split('x'));c=Ly//2;R=int(sys.argv[5]) if kind=="rect" else 0;Y=np.arange(Ly)
        l,r=(0*Y,0*Y+1) if kind=="half" else ((Y==c-R)*1,(abs(Y-c)<=R)*1)
        print(f"{kind}{R or ''} Z{N} {Ly}x{H}: "+" ".join(f"T={T:g}:{d:+.4f}" for T,d in zip(Ts,D(N,Ly,H,Ts,l,r,N==3))),f"[{time.time()-t:.0f}s]",flush=True)
