"""等方・単純ループどうしの反例を整数だけで。iso_simple.py と同じ配置（全列を陽に並べる）。領域の単純さも確かめて図を出す。"""
import sys,numpy as np,mpmath
from fractions import Fraction
from zn_direct import simple
def cols(Ly,d,mar):
    l=[1]+[0]*(Ly-1);r=[1]*(Ly-1)+[0];nl=(d-1)//2
    base=[l[:] for _ in range(mar+1+nl)]+[r[:] for _ in range(d-1-nl+1+mar)]
    def q(i,j):
        c=[x[:] for x in base];c[mar][1]=i;c[mar+d][Ly-2]=j;return c
    return q
def W_all(N,w,Ly,d,mar):
    n=2*Ly;S=np.indices((N,)*n).reshape(n,-1);w=np.array(w,dtype=object);q=cols(Ly,d,mar)
    b=np.array([1]*S.shape[1],dtype=object)
    for y in range(Ly-1):
        for h in(0,1):b=b*w[(S[2*y+h]-S[2*y+2+h])%N]
    C={}
    def lay(c):
        c=tuple(c)
        if c not in C:
            r=b
            for y in range(Ly):r=r*w[(S[2*y]-S[2*y+1]+c[y])%N]
            C[c]=r
        return C[c]
    def T(v):
        for _ in range(n):
            M=v.reshape(N,-1);v=np.stack([sum(w[(a-c)%N]*M[c] for c in range(N)) for a in range(N)]).T.ravel()
        return v
    # 左から j の列の手前まで(i=0,1)、右から j の列まで(j=0,1)
    def left(i):
        v=lay(q(i,0)[0])
        for c in q(i,0)[1:mar+d]:v=T(v)*lay(c)
        return T(v)
    def right(j):
        c=q(0,j)[::-1];v=lay(c[0])
        for x in c[1:mar+1]:v=T(v)*lay(x)
        return v
    Lf=[left(0),left(1)];R=[right(0),right(1)]
    return {(i,j):int((Lf[i]*R[j]).sum()) for i in(0,1) for j in(0,1)}
if __name__=="__main__":
    N=int(sys.argv[1]);w=eval(sys.argv[2]);Ly=int(sys.argv[3]);mar=int(sys.argv[5])
    for d in map(int,sys.argv[4].split(',')):
        q=cols(Ly,d,mar);X=len(q(0,0));ok=[]
        for i in(0,1):
            for j in(0,1):ok.append(simple(sum(q(i,j)[x][y]<<(x*Ly+y) for x in range(X) for y in range(Ly)),X,Ly))
        W=W_all(N,w,Ly,d,mar);D=Fraction(W[1,1]*W[0,0],W[1,0]*W[0,1])-1
        print(f"Z{N} w={w} 平面 {X}x{Ly} 上下1層 d={d}: 4領域とも単純={all(ok)}  D={mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,6)}",flush=True)
        if len(sys.argv)>6:
            for y in range(Ly):print("   "+"".join("i" if (x,y)==(mar,1) else "j" if (x,y)==(mar+d,Ly-2) else ".#"[q(0,0)[x][y]] for x in range(X)))
