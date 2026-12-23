"""iso_long と同じ量を、桁落ちなしで長い距離まで。det = (x1.y1)(x0.y0)-(x1.y0)(x0.y1) は x1→x1-αx0, y1→y1-βy0 で不変なので、
真空（最大固有ベクトル）の成分を毎回引き、大きさは対数で持つ。丸めで電荷の違う成分が混ざるので、毎回 Z_N の大域変換で平均する(free/per のとき)。出力は sign と log10|D|、D=W(ij)W/(W(i)W(j))-1。
q は「i から数えて左 nl 層は外、残りは中」の半平面。pattern=0 は間が全部外、1 は間が全部中、h は半々。"""
import sys,numpy as np,time
from iso_long import setup
def far(N,Ly,H,z,bc,ds,pat='h',mar=3):
    layer,T,e=setup(N,Ly,H,z,bc);c=Ly//2;f=lambda b,v:[v if y==c else b for y in range(Ly)]
    lo,hi=(1,1) if pat=='1' else (0,0) if pat=='0' else (0,1)
    Lo,L1,Li,Lj=layer([lo]*Ly),layer([hi]*Ly),layer(f(lo,1)) if lo==0 else layer(f(1,0)),layer(f(hi,0)) if hi==1 else layer(f(0,1))
    n0=Ly*H
    def sym(v):
        if bc=='ghost':return v
        u=v.reshape((N,)*n0);return (sum(np.roll(u,k,range(n0)) for k in range(N))/N).ravel()
    def ground(L):                                      # M v = L*T(v) の最大固有ベクトル g。v→T(v*L) の左固有ベクトルは L*g'
        v=e*L
        for _ in range(400):
            u=L*T(v);u/=u.max()
            if abs(u-v).max()<1e-17:break
            v=u
        return u
    g0,g1=ground(Lo),ground(L1)
    x0=e;y0=e*L1
    for _ in range(mar):x0=T(x0*Lo);x0/=x0.max();y0=T(y0)*L1;y0/=y0.max()
    # 層 i の直前の状態 x0、層 j の直後の状態 T(y0)
    x1=T(x0*Li);x0=T(x0*Lo);R=T(y0);y1=R*Lj;y0=R*L1
    t1=T(g1)
    dx=lambda x1,x0:x1-x0*((x1*g0).sum()/(x0*g0).sum());dy=lambda y1,y0:y1-y0*((y1*t1).sum()/(y0*t1).sum())
    X=[(x0/x0.max(),x1,0.)];Y=[(y0/y0.max(),y1,0.)]
    # 正規化のため x1/x0, y1/y0 の実際の比も別に持つ
    ax,ay=x1,y1;AX=[(x0,ax)];AY=[(y0,ay)]
    a,b,l=X[0];b=sym(dx(b,a));s=abs(b).max();X=[(a,b/s,float(np.log10(s/AX[0][0].max())))]
    a,b,l=Y[0];b=sym(dy(b,a));s=abs(b).max();Y=[(a,b/s,float(np.log10(s/AY[0][0].max())))]
    ax/=x0.max();x0=X[0][0];ay/=y0.max();y0=Y[0][0]
    AX=[ax];AY=[ay];n=max(ds)
    def step(op,S,A,d):
        p,q,l=S[-1];p2=op(p);s0=p2.max();q2=sym(op(q))/s0;p2=p2/s0;A.append(op(A[-1])/s0)
        q2=d(q2,p2);s=abs(q2).max();S.append((p2,q2/s,l+float(np.log10(s))))
    hx=(n-1)//2 if pat=='h' else n-1
    for _ in range(hx):step(lambda v:T(v*Lo),X,AX,dx)
    for _ in range(n-1-(n-1)//2 if pat=='h' else 0):step(lambda v:T(v)*L1,Y,AY,dy)
    out=[]
    for d in ds:
        nl=(d-1)//2 if pat=='h' else d-1;nr=d-1-nl
        p,q,l=X[nl];r,s,m=Y[nr];v=lambda a,b:(a*b).sum()
        sg=1 if pat=='h' else -1;det=sg*(v(q,r)*v(p,s)-v(q,s)*v(p,r));den=v(p,r)*v(AX[nl],AY[nr])
        out.append((d,int(np.sign(det)),float(np.log10(abs(det/den)))+l+m))
    return out
if __name__=="__main__":
    N,Ly,H=map(int,sys.argv[1:4]);bc,pat=sys.argv[4],sys.argv[5];ds=list(map(int,sys.argv[7].split(',')))
    for z in map(float,sys.argv[6].split(',')):
        print(f"Z{N} Ly={Ly} H={H} {bc} 間={pat} z={z}: "+" ".join(f"{d}:{'+' if s>0 else '違反−'}{l:.1f}" for d,s,l in far(N,Ly,H,z,bc,ds,pat)),flush=True)
