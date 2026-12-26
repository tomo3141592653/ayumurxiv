"""Integer arithmetic. Plane Lx x Ly, one layer of cubes on each side, free boundary conditions, Wilson action with rational
weights. The columns of the region are listed from the left; two cells i, j are added, and D'=Z11*Z00/(Z10*Z01)-1 is
returned as an exact rational. Usage: exact.py N q Ly m d leftG+b rightG+b z [z_plane]
 m: column pattern of the middle part (bit y set = row y in the region), repeated d times.
 leftG+b: the k columns at the left end as a binary string (bit x*Ly+y = cell (x,y), x counted from the end), and the bit b of cell i.
 rightG+b: the same for the right end and cell j.  z: the weight w(1) (an integer n means 1/n, or a/b).  z_plane: w(1) of the plaquettes in the plane, if different.
N=4: w=(1,z,z^2,z), z=e^{-beta}. N=6: w=(1,z,z^3,z^4,z^3,z), z=e^{-beta/2}. N=2: w=(1,z), z=e^{-2 beta}."""
import sys,numpy as np,mpmath
from fractions import Fraction as F
from math import lcm
def hint(N,z):
    w={2:[1,z],3:[1,z,z],4:[1,z,z*z,z],6:[1,z,z**3,z**4,z**3,z]}[N]
    c={2:[1,-1],4:[1,0,-1,0],6:[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)],3:[F(1),F(-1,2),F(-1,2)]}[N]
    h=[sum(F(w[f])*c[s*f%N] for f in range(N)) for s in range(N)];m=1
    for x in h:m=lcm(m,x.denominator)
    return [int(x*m) for x in h]
def Z4(N,q,Ly,cols,pi,pj,h,c=None):
    """cols: 列ごとのマスク（i,j を含まない）。pi=(列,y), pj=(列,y)。返り値 Z[a][b]"""
    n=2*Ly;S=np.indices((N,)*n).reshape(n,-1);h=np.array(h,dtype=object);c=h if c is None else np.array(c,dtype=object);one=np.array([1]*N**n,dtype=object)
    base=one.copy()
    for y in range(Ly):
        for t in(0,1):
            base=base*h[S[2*y+t]]**(1+(y==0)+(y==Ly-1))
            if y+1<Ly:base=base*h[(S[2*y+t]-S[2*y+2+t])%N]
    end=one.copy()
    for a in range(n):end=end*h[S[a]]
    C={}
    def col(m):
        if m not in C:
            x=base
            for y in range(Ly):x=x*c[(S[2*y]-S[2*y+1]+q*(m>>y&1))%N]
            C[m]=x
        return C[m]
    W=np.array([[h[(a-c)%N] for c in range(N)] for a in range(N)],dtype=object)
    def T(v):
        for _ in range(n):v=(W@v.reshape(N,-1)).T.ravel()
        return v
    X=len(cols);mid=(pi[0]+pj[0]+1)//2;assert pi[0]<mid<=pj[0]
    def left(a):
        v=None
        for x in range(mid):
            m=cols[x]|(a<<pi[1] if x==pi[0] else 0);v=(end if x==0 else T(v))*col(m)
        return T(v)
    def right(b):
        v=None
        for x in range(X-1,mid-1,-1):
            m=cols[x]|(b<<pj[1] if x==pj[0] else 0);v=(end if x==X-1 else T(v))*col(m)
        return v
    L=[left(0),left(1)];R=[right(0),right(1)];return [[int((a*b).sum()) for b in R] for a in L]
def build(Ly,m,d,gl,gr,k):
    """long.py の表記から列の並びと i,j の位置を作る"""
    def parse(s):
        g,b=s.split('+');g=int(g,2);b=int(b);return [g>>(x*Ly)&(2**Ly-1) for x in range(k)],(b//Ly,b%Ly)
    cl,pi=parse(gl);cr,pj=parse(gr);cols=cl+[m]*d+cr[::-1];return cols,pi,(len(cols)-1-pj[0],pj[1])
if __name__=="__main__":
    N,q,Ly,m,d=map(int,sys.argv[1:6]);gl,gr=sys.argv[6:8];z=F(sys.argv[8]) if '/' in sys.argv[8] else F(1,int(sys.argv[8]));k=len(gl.split('+')[0])//Ly
    zp=F(sys.argv[9]) if len(sys.argv)>9 else None    # 面のプラケットだけ別の z（有理数 a/b）にするとき
    cols,pi,pj=build(Ly,m,d,gl,gr,k);Z=Z4(N,q,Ly,cols,pi,pj,hint(N,z),hint(N,zp) if zp else None);D=F(Z[1][1]*Z[0][0],Z[1][0]*Z[0][1])-1
    for y in range(Ly):print("   "+"".join("i" if (x,y)==pi else "j" if (x,y)==pj else ".#"[cols[x]>>y&1] for x in range(len(cols))))
    print(f"Z{N} q={q} z={z}"+(f" plane z={zp}" if zp else "")+f" strip {len(cols)}x{Ly}: D'={mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,8)}  sign={'negative (violation)' if D<0 else 'positive' if D>0 else '0'}",flush=True)
