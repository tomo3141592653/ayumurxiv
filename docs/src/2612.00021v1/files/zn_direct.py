"""一様な立方格子の Z_N を直接和（全部正の項だけ）で。FFT の丸めの影響がない。平面 Lx×Ly、上下 depth 層、ゲージ側は自由境界。
bc は平面を貫く双対ボンド＝平面内のプラケットの結合。単純ループの組だけの最小も出す。"""
import itertools, numpy as np
from scipy.special import ive
def run(N,Lx,Ly,b,bc,depth):
    n=Lx*Ly;k=np.arange(N)
    W=lambda b:sum(ive(np.abs(k+N*m),b) for m in range(-12,13))            # 正の項だけの双対の重み
    w=W(b);w=w/w[0];c=W(bc);c=c/c[0];d=(k[:,None]-k[None])%N;B=w[d];sh=lambda x,*a:x.reshape([N if i in a else 1 for i in range(n)])
    v0=np.ones((N,)*n)
    for x in range(Lx):
        for y in range(Ly):
            i=x*Ly+y;v0=v0*sh(w**((x==0)+(x==Lx-1)+(y==0)+(y==Ly-1)),i)
            for j in ([i+Ly] if x+1<Lx else [])+([i+1] if y+1<Ly else []):v0=v0*sh(B,i,j)
    v=v0
    for a in range(n):v=v*sh(w,a)
    for _ in range(depth-1):
        for a in range(n):v=np.moveaxis(np.tensordot(B,v,(1,a)),0,a)
        v=v0*v;v=v/v.max()
    K=[c[(k[:,None]-k[None]+q)%N] for q in (0,1)];L=np.zeros(2**n)
    for q in range(2**n):
        u=v
        for a in range(n):u=np.moveaxis(np.tensordot(K[q>>a&1],u,(1,a)),0,a)
        L[q]=np.log((u*v).sum())
    return L
def simple(A,Lx,Ly):
    c={divmod(i,Ly) for i in range(Lx*Ly) if A>>i&1}
    if not c:return True
    s=[min(c)];seen=set(s)
    while s:
        x,y=s.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in c and q not in seen:seen.add(q);s.append(q)
    if seen!=c:return False
    # 外側が8近傍なしで連結（穴なし・角接触なし）
    o={(x,y) for x in range(-1,Lx+1) for y in range(-1,Ly+1)}-c;s=[(-1,-1)];z=set(s)
    while s:
        x,y=s.pop()
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in o and q not in z:z.add(q);s.append(q)
    return z==o
def mins(L,Lx,Ly):
    n=Lx*Ly;ix=np.arange(2**n);S=np.array([simple(a,Lx,Ly) for a in ix]);out=[]
    A,B=np.meshgrid(ix,ix);A=A.ravel();B=B.ravel();D=L[A|B]+L[A&B]-L[A]-L[B];ok=((A&B)!=A)&((A&B)!=B)
    for m in (ok,ok&S[A]&S[B]&S[A|B]&S[A&B]):
        i=np.where(m)[0][D[m].argmin()];out.append((D[i],bin(A[i]),bin(B[i])))
    return out
if __name__=="__main__":
    for tag in ("平面の結合だけ弱い(1e-3)","等方"):
        for N,Lx,Ly in ((3,1,5),(3,2,3),(3,1,8),(3,2,4),(5,1,5),(5,2,3)):
            for depth in (1,3):
                r=[(*mins(run(N,Lx,Ly,b,b if tag=="等方" else 1e-3,depth),Lx,Ly),b) for b in (.3,.6,.9,1.2,1.6,2.2)]
                f=lambda t:min(((x[t],x[2]) for x in r),key=lambda z:z[0][0]);a,s=f(0),f(1)
                print(f"{tag} Z{N} {Lx}x{Ly} 上下{depth}: 全領域 {a[0][0]:.2e}(β={a[1]}) 単純ループ {s[0][0]:.2e}(β={s[1]}, A={s[0][1]} B={s[0][2]})",flush=True)
