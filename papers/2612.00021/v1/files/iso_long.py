"""等方な Z_N・3次元で、離れた2マス i,j の D = logW(q+ij)+logW(q)-logW(q+i)-logW(q+j) を転送行列で厳密に。
平面 X×Ly（x が転送の向き）、上下 H/2 層ずつ。双対の重み w はどのボンドも同じ（等方）。q は x>=m を1とする半平面。
bc: free=双対の自由境界（端のプラケットに磁束なし）, ghost=ゲージ側の自由境界, per=y 周期（残りは free）。"""
import sys, numpy as np, time
F=np.longdouble
def setup(N,Ly,H,z,bc):
    w=np.full(N,F(1)) ; k=np.arange(N)
    # z: 磁束1本の重み e^{-β(1-cos)}。Z3 では一意。Z_N は時計型 exp(β(cos-1)) を z=exp(-β(1-cos2π/N)) で
    be=-np.log(F(z))/(1-np.cos(2*F(np.pi)/N)); g=np.exp(be*(np.cos(2*F(np.pi)*k/N)-1))
    w=np.array([(g*np.cos(2*F(np.pi)*k*m/N)).sum() for m in k]);w/=w[0]
    n=Ly*H;d=(k[:,None]-k[None])%N;B=w[d];id=lambda y,h:y*H+h
    sh=lambda x,i,j:(x if i<j else x.T).reshape([N if a in(i,j) else 1 for a in range(n)])
    s1=lambda x,i:x.reshape([N if a==i else 1 for a in range(n)])
    D0=np.ones((N,)*n,F)
    for y in range(Ly):
        for h in range(H):
            if h+1<H and h!=H//2-1:D0=D0*sh(B,id(y,h),id(y,h+1))
            if y+1<Ly:D0=D0*sh(B,id(y,h),id(y+1,h))
            elif bc=="per" and Ly>2:D0=D0*sh(B,id(0,h),id(y,h))
            if bc=="ghost":
                D0=D0*s1(w**(2 if Ly==1 else int(y in(0,Ly-1))),id(y,h))
                if h in(0,H-1):D0=D0*s1(w,id(y,h))
    P=[w[(d+q)%N] for q in (0,1)]
    def layer(qs):
        r=D0
        for y in range(Ly):r=r*sh(P[qs[y]],id(y,H//2-1),id(y,H//2))
        return r.ravel()
    def T(v):
        for _ in range(n):v=(v.reshape(N,-1).T@B).ravel()
        return v
    end=np.ones((N,)*n,F)
    if bc=="ghost":
        for a in range(n):end=end*s1(w,a)
    return layer,T,end.ravel()
def run(N,Ly,H,z,bc,ds,mar=2,m=None):
    layer,T,e=setup(N,Ly,H,z,bc);o=[0]*Ly;l=[1]*Ly;c=Ly//2
    f=lambda b,v:[v if y==c else b for y in range(Ly)]
    Lo,L1,Li,Lj=layer(o),layer(l),layer(f(0,1)),layer(f(1,0))   # 外, 中, 外の島 i, 中の穴 j
    out=[]
    nm=lambda v:v/v.max()
    v=e
    for _ in range(mar):v=nm(T(v*Lo))
    r=e
    for _ in range(mar):r=nm(T(r*L1))
    a0,a1=T(v*Lo),T(v*Li);b1,b0=r*L1,r*Lj      # q_i=0/1, q_j=1/0（b は右から、T を掛ける前）
    s=max(a0.max(),a1.max());a0/=s;a1/=s;s=max(b0.max(),b1.max());b0/=s;b1/=s
    for d in range(1,max(ds)+1):
        # i と j の間は d-1 層。左の (d-1)//2 層は外、残りは中
        if d in ds:
            nl=(d-1)//2;x0,x1,y0,y1=a0,a1,b0,b1
            for _ in range(nl):x0,x1=T(x0*Lo),T(x1*Lo);s=max(x0.max(),x1.max());x0,x1=x0/s,x1/s
            for _ in range(d-1-nl):y0,y1=T(y0)*L1,T(y1)*L1;s=max(y0.max(),y1.max());y0,y1=y0/s,y1/s
            W=lambda x,y:(x*y).sum()
            A,Bb,C,E=W(x1,y1),W(x0,y0),W(x1,y0),W(x0,y1)
            out.append((d,float((A*Bb-C*E)/(C*E))))
    return out
if __name__=="__main__":
    N,Ly,H=map(int,sys.argv[1:4]);bc=sys.argv[4];t=time.time()
    for z in map(float,sys.argv[5].split(',')):
        print(f"Z{N} Ly={Ly} H={H} {bc} z={z}: "+"  ".join(f"{d}:{D:.1e}" for d,D in run(N,Ly,H,z,bc,list(map(int,sys.argv[6].split(','))))),f"[{time.time()-t:.0f}s]",flush=True)
