"""等方・単純ループどうし。幅 Ly>=3 の帯（y は自由境界）で、共通部分 C を
 行0=全部中（細い指） / 行Ly-1=全部外（細い水路） / 間の行=左は外・右は中 とし、
 i=行1の左側（指に付くこぶ）、j=行Ly-2の右側（水路に接する欠け）を足す。C, C+i, C+j, C+i+j はどれも穴も角接触も無い。
計算は iso_far と同じ（真空を引き去り、電荷で射影）。"""
import sys,numpy as np
from iso_long import setup
def simple(N,Ly,H,z,ds,bc="free",mar=3):
    n0=Ly*H;gb=N**n0*16*(4*(max(ds)+4)+20)/1e9
    if gb>2.5:raise SystemExit(f'配列の見込みが {gb:.1f}GB。幅・層・距離を小さくする')
    layer,T,e=setup(N,Ly,H,z,bc)
    l=[1]+[0]*(Ly-1);r=[1]*(Ly-1)+[0];li=l[:];li[1]=1;rj=r[:];rj[Ly-2]=0
    Lo,L1,Li,Lj=map(layer,(l,r,li,rj))
    def sym(v):
        if bc=="ghost":return v
        u=v.reshape((N,)*n0);return (sum(np.roll(u,k,range(n0)) for k in range(N))/N).ravel()
    def ground(L):
        v=e*L
        for _ in range(300):
            u=L*T(v);u/=u.max()
            if abs(u-v).max()<1e-17:break
            v=u
        return u
    g0,t1=ground(Lo),T(ground(L1));dot=lambda a,b:(a*b).sum()
    x0=e;y0=e*L1
    for _ in range(mar):x0=T(x0*Lo);x0/=x0.max();y0=T(y0)*L1;y0/=y0.max()
    R=T(y0);S={}
    for nm,a0,a1,op,g in (("x",T(x0*Lo),T(x0*Li),lambda v:T(v*Lo),g0),("y",R*L1,R*Lj,lambda v:T(v)*L1,t1)):
        s0=a0.max();p=a0/s0;act=a1/s0;q=sym(act-p*(dot(act,g)/dot(p,g)));s=abs(q).max();L=[(p,q/s,float(np.log10(s)),act)]
        for _ in range(max(ds)//2+1):
            p,q,m,act=L[-1];p2=op(p);s0=p2.max();p2/=s0;q2=sym(op(q))/s0;q2=q2-p2*(dot(q2,g)/dot(p2,g));s=abs(q2).max();L.append((p2,q2/s,m+float(np.log10(s)),op(act)/s0))
        S[nm]=L
    out=[]
    for d in ds:
        nl=(d-1)//2;p,q,l1,ax=S["x"][nl];r_,s,m,ay=S["y"][d-1-nl]
        det=dot(q,r_)*dot(p,s)-dot(q,s)*dot(p,r_);out.append((d,int(np.sign(det)),float(np.log10(abs(det/(dot(p,r_)*dot(ax,ay)))))+l1+m))
    return out
if __name__=="__main__":
    N,Ly,H=map(int,sys.argv[1:4]);bc=sys.argv[6] if len(sys.argv)>6 else "free"
    for z in map(float,sys.argv[4].split(',')):
        print(f"単純ループ Z{N} Ly={Ly} H={H} {bc} z={z}: "+" ".join(f"{d}:{'+' if s>0 else '違反−'}{l:.1f}" for d,s,l in simple(N,Ly,H,z,list(map(int,sys.argv[5].split(','))),bc)),flush=True)
