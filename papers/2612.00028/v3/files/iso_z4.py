"""等方な Z4（z=w(1)=1/5, w(2)=z^2, 標準 Wilson 作用, 上下1層, 境界は凍結）で、同じ領域の電荷1と電荷2の D を整数だけで。
四つの領域とも単純ループ。平面の幅 Ly, 双対スピンでなく磁束（電流）の側の転送行列: 列の間を流れる磁束 J を状態に持つ。
ここでは等価なスピンの形（ボンドの重み=磁束の重みのフーリエ変換を整数に）で、電荷 q のずらしだけ変える。"""
import sys,numpy as np
from fractions import Fraction
import mpmath
def run(N,w,Ly,d,mar,q):
    n=2*Ly;S=np.indices((N,)*n).reshape(n,-1);w=np.array(w,dtype=object)
    l=[1]+[0]*(Ly-1);r=[1]*(Ly-1)+[0];nl=(d-1)//2;base=[l]*(mar+1+nl)+[r]*(d-nl+mar)
    b=np.array([1]*N**n,dtype=object)
    for y in range(Ly-1):
        for h in(0,1):b=b*w[(S[2*y+h]-S[2*y+2+h])%N]
    C={}
    def lay(c):
        c=tuple(c)
        if c not in C:
            x=b
            for y in range(Ly):x=x*w[(S[2*y]-S[2*y+1]+q*c[y])%N]
            C[c]=x
        return C[c]
    W=np.array([[w[(a-c)%N] for c in range(N)] for a in range(N)],dtype=object)
    def T(v):
        for _ in range(n):v=(W@v.reshape(N,-1)).T.ravel()
        return v
    def c1(c,i):c=c[:];c[1]=i;return c
    def c2(c,j):c=c[:];c[Ly-2]=j;return c
    m=mar+(d+1)//2                     # 左右から真ん中で出会う
    def left(i):
        v=lay(base[0]) if mar else lay(c1(base[0],i))
        for x in range(1,m):v=T(v)*lay(c1(base[x],i) if x==mar else base[x])
        return T(v)
    def right(j):
        X=len(base);v=lay(base[-1]) if mar else lay(c2(base[-1],j))
        for x in range(X-2,m-1,-1):v=T(v)*lay(c2(base[x],j) if x==mar+d else base[x])
        return v
    L=[left(0),left(1)];R=[right(0),right(1)];Z=[[int((a*c).sum()) for c in R] for a in L]
    return Fraction(Z[1][1]*Z[0][0],Z[1][0]*Z[0][1])-1
if __name__=="__main__":
    Ly,mar=int(sys.argv[1]),int(sys.argv[2]);f=lambda D:mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,5)
    for d in map(int,sys.argv[3].split(',')):
        # z=1/5: 双対の重み (1+z)^2, 1-z^2, (1-z)^2 → 36,24,16 → 9:6:4
        print(f"Z4 z=1/5 Ly={Ly} d={d}: 電荷1 D={f(run(4,(9,6,4,6),Ly,d,mar,1))}  電荷2 D={f(run(4,(9,6,4,6),Ly,d,mar,2))}  Z2(z=1/5) (1+D)^2-1={f((1+run(2,(3,2),Ly,d,mar,1))**2-1)}",flush=True)
