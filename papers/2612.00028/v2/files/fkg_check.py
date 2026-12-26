"""Z₂ の証明の鍵（折り返した測度 μ の FKG 格子条件）が Z₆ で残るかを直接確かめる。
Z(A)=Σ_d μ(d)Π_x c(d_x+3·1_A(x))、d_x=面を挟む上下の双対スピンの差、μ(d)=Σ_s V(s)V(s−d)（V=上半分の重み、面の結合によらない）。
c(d+3)/c(d) は |d|（0<1<2<3）について単調なので、ν(|d|)=Σ_{符号} μ が {0,1,2,3}^n で格子条件
ν(a∨b)ν(a∧b)≥ν(a)ν(b) を満たせば D≥0 が面の結合によらず出る。満たさない組の数と最悪の比を出す。
使い方: fkg_check.py N Lx Ly β"""
import sys,itertools,numpy as np
from charge_ssa import hat,state
N,Lx,Ly=map(int,sys.argv[1:4]);b=float(sys.argv[4]);n=Lx*Ly;h=hat(N,{1:b})
V=state(N,Lx,Ly,1,lambda *a:h,lambda *a:h,lambda *a:h).reshape((N,)*n)
mu=np.zeros((N,)*n)                                               # autocorrelation by direct sums of positive terms (an FFT loses the small values)
for d in itertools.product(range(N),repeat=n):mu[d]=(V*np.roll(V,d,axis=tuple(range(n)))).sum()
ab=np.minimum(np.arange(N),N-np.arange(N));M=N//2+1;nu=np.zeros((M,)*n)
for d in itertools.product(range(N),repeat=n):nu[tuple(ab[list(d)])]+=mu[d]
pts=list(itertools.product(range(M),repeat=n));bad=0;worst=(9,)
for a in pts:
    for c in pts:
        if a<c:
            up=tuple(map(max,a,c));dn=tuple(map(min,a,c))
            if up in(a,c):continue
            r=nu[up]*nu[dn]/(nu[a]*nu[c])
            if r<1-1e-12:bad+=1
            if r<worst[0]:worst=(r,a,c)
print(f"Z{N} {Lx}x{Ly} β={b}: unordered pairs violating the lattice condition={bad}  smallest nu(a v b)nu(a ^ b)/(nu(a)nu(b))={worst[0]:.4f} (a={worst[1]}, b={worst[2]})")
