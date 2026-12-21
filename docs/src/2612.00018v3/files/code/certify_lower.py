"""下限の証明書: W_n の頂点を有理数の位置に置き、E(W_n) の上からの値を整数だけで出す。T(W_n)=2n は Lean で証明済み（TriwayMesh.lean）なので、T/E ≥ 2n/(上からの値)。
位置は重心座標 (a/D, b/D, c/D)、a+b+c=D。距離² = ((da)²+(db)²+(dc)²)/2 / D²（辺1の正三角形）。平方根は isqrt で上へ丸める。
使い方: certify_lower.py 最大のn [出力.npz] ／ certify_lower.py --check FILE.npz"""
import sys,math,numpy as np
from math import isqrt
from fractions import Fraction as Fr
D=10**12; SC=10**6          # 長さの単位は 1/(D*SC)
def up(d2):                  # sqrt(d2/2)·SC の切り上げ（d2 は整数）
    v=d2*SC*SC; q=-(-v//2); r=isqrt(q); return r if r*r>=q else r+1
def check(n,B):
    """B[(i,j)] = 重心座標の整数3つ（和 D）。網は定義からここで組み直す"""
    k=n-1; half=0; one=0; ver={(D,0,0)}
    P={(i,j):tuple(int(v) for v in B[m]) for m,(i,j) in enumerate((i,j) for i in range(n) for j in range(n-i))}
    assert all(sum(p)==D for p in P.values()) and len(P)==n*(n+1)//2
    d=lambda p,q:up(sum((x-y)**2 for x,y in zip(p,q)))
    E=0
    for (i,j),p in P.items():
        for a,b in ((1,-1),(1,0),(0,1)):      # l を減らす・移す 3方向
            q=P.get((i+a,j+b))
            if q is not None: half+=d(p,q); E+=1
        for c,z in enumerate((i,j,k-i-j)):
            if z==0: one+=d(p,tuple(D*(c==t) for t in range(3))); E+=1
    assert E==3*n*(n-1)//2+3*n
    s=Fr(half,2*D*SC)+Fr(one,D*SC); return s
def show(n,B):
    s=check(n,B); r=Fr(2*n)/s; fl=r.numerator*10**9//r.denominator
    print(f'n={n} E/n ≤ {float(s/n):.10f}  T/E ≥ {fl//10**9}.{fl%10**9:09d}（切り捨て、整数の検査）',flush=True); return r
if __name__=='__main__':
    if sys.argv[1]=='--check': z=np.load(sys.argv[2]); show(int(z['n']),z['B']); sys.exit()
    sys.path.insert(0,__file__.rsplit('/',1)[0])
    from limit2 import arrays,solve,C3
    from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
    import time
    M=int(sys.argv[1]); n=4; prev=None
    Ci=np.linalg.inv(np.vstack([C3.T,np.ones(3)]))
    while n<=M:
        t=time.time(); P,I,J=arrays(n); q=P[:,:2]/(n-1)
        if prev is None: from mesh_family import U; X0=-(P-(n-1)/3)@U*.1/n
        else:
            q0,Xp=prev; X0=LinearNDInterpolator(q0,Xp)(q); b=np.isnan(X0[:,0]); X0[b]=NearestNDInterpolator(q0,Xp)(q[b])
        s,res,X=solve(n,X0,I,J); prev=(q,X)
        b=(Ci@np.vstack([X.T,np.ones(len(X))])).T; b=np.rint(b*D).astype(np.int64); b[:,2]=D-b[:,0]-b[:,1]
        o=np.lexsort((P[:,1],P[:,0])); B=b[o]
        show(n,B); print(f'   小数の値 {s/n:.10f} 下から {(s-res)/n:.10f} {time.time()-t:.0f}s',flush=True)
        if len(sys.argv)>2: np.savez_compressed(sys.argv[2],n=n,B=B)
        n*=2
