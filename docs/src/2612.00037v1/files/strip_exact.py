"""帯の判定（asym.py、浮動小数点の主モード）で出た破れを、有限の長さの帯で整数演算で確かめる。
00028 v3/files の exact.py（面の上下1層）を、asym.py と同じ並べ方で上下 DEP 層に広げたもの。
重みは exact.hint の有理数の Wilson 作用（Z6: w=(1,z,z^3,z^4,z^3,z), z=e^{-β/2}）、面のプラケットだけ z_plane。
使い方: DEP=2 strip_exact.py N q Ly m d leftG+b rightG+b z z_plane   （G+b の書き方は exact.py と同じ）
出力: D'=Z11*Z00/(Z10*Z01)-1 の厳密な有理数の符号（負なら強劣加法性の破れ）
環境変数 BITS>0 なら certify_long.py と同じく、各列のあとでベクトルを2の冪で割って切り捨て、最大の成分を BITS ビットに保つ。
項は全部正なので、切り捨てによる各 Z の相対誤差は各回の 1/（最小の成分）の和 err 以下。|D'|>8*err なら符号は確定。
1/lo は 2^(1−lo のビット数) で上から抑えて分数のまま正確に足す。列の重みを丸めたときは、その重みを使うたびに誤差を足す（12/30 codex の監査で直した）。
4つの Z のどれも L[a]·R[b] で、ベクトルごとの倍率は比 Z11*Z00/(Z10*Z01) で消える。"""
import os,sys,numpy as np,mpmath
from fractions import Fraction as F
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # asym.py, col.py, exact.py are from ayumuRxiv:2612.00028v3
from exact import hint,build
DEP=int(os.environ.get("DEP","1"));BITS=int(os.environ.get("BITS","0"));ERR=[F(0)]
def Zd(N,q,Ly,cols,pi,pj,h,c):
    D=DEP;n=2*Ly*D;S=np.indices((N,)*n,dtype=np.int8).reshape(n,-1);ax=lambda y,t,l:(2*y+t)*D+l   # t=0 が上、l=0 が面に接する層
    h=np.array(h,dtype=object);c=np.array(c,dtype=object);one=np.array([1]*N**n,dtype=object)
    base=one.copy()
    for y in range(Ly):
        for t in(0,1):
            for l in range(D):
                base=base*h[S[ax(y,t,l)]]**((y==0)+(y==Ly-1)+(l==D-1))
                if y+1<Ly:base=base*h[(S[ax(y,t,l)]-S[ax(y+1,t,l)])%N]
                if l+1<D:base=base*h[(S[ax(y,t,l)]-S[ax(y,t,l+1)])%N]
    end=one.copy()
    for a in range(n):end=end*h[S[a]]
    C={};CACHE=os.environ.get("NOCACHE","0")=="0"   # NOCACHE=1 で列の重みを毎回作る（幅2以上でメモリを減らす）
    def col(m):
        if m not in C:
            x=base
            for y in range(Ly):x=x*c[(S[ax(y,0,0)]-S[ax(y,1,0)]+q*(m>>y&1))%N]
            e0=ERR[0];x=cut(x);e=ERR[0]-e0;ERR[0]=e0   # 列の重みの丸めの誤差は使う回ごとに数える
            C[m]=(x,e)
            if not CACHE:x,e=C.pop(m)
            else:x,e=C[m]
        else:x,e=C[m]
        ERR[0]+=e;return x
    W=np.array([[h[(a-b)%N] for b in range(N)] for a in range(N)],dtype=object)
    def cut(v):
        if not BITS:return v
        s=max(int(v.max()).bit_length()-BITS,0)
        if s==0:return v                                  # 切り捨てなし＝誤差なし
        v=v>>s;lo=int(v.min());assert lo>2**60;ERR[0]+=F(1,2**(lo.bit_length()-1));return v   # 1/lo ≤ 2^(1−ビット数)
    def T(v):
        for _ in range(n):v=(W@v.reshape(N,-1)).T.ravel()
        return cut(v)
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
if __name__=="__main__":
    N,q,Ly,m,d=map(int,sys.argv[1:6]);gl,gr=sys.argv[6:8];z=F(sys.argv[8]);zp=F(sys.argv[9]);k=len(gl.split('+')[0])//Ly
    cols,pi,pj=build(Ly,m,d,gl,gr,k);Z=Zd(N,q,Ly,cols,pi,pj,hint(N,z),hint(N,zp));D=F(Z[1][1]*Z[0][0],Z[1][0]*Z[0][1])-1
    b=-2*mpmath.log(mpmath.mpf(z.numerator)/z.denominator);r=mpmath.log(mpmath.mpf(zp.numerator)/zp.denominator)/mpmath.log(mpmath.mpf(z.numerator)/z.denominator)
    for y in range(Ly):print("   "+"".join("i" if (x,y)==pi else "j" if (x,y)==pj else ".#"[cols[x]>>y&1] for x in range(len(cols))))
    print(f"Z{N} q={q} DEP={DEP} z={z} (β={mpmath.nstr(b,8)}) plane z={zp} (r={mpmath.nstr(r,8)}) strip {len(cols)}x{Ly}: "
          f"D'={mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,8)}  sign={'negative (violation)' if D<0 else 'positive' if D>0 else '0'}"+(f"  rounding error 8ε<2^{-((8*ERR[0]).denominator.bit_length()-1-(8*ERR[0]).numerator.bit_length())}(≈{mpmath.nstr(mpmath.mpf(2)**(-((8*ERR[0]).denominator.bit_length()-1-(8*ERR[0]).numerator.bit_length())),2)}) -> {'certified' if abs(D)>8*ERR[0] and ERR[0]<F(1,4) else 'UNDECIDED'}" if BITS else " (exact)"),flush=True)
