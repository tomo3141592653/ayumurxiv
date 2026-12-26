"""長い帯の極限（主モードの増分の符号が混ざるか、asym.py の判定）で、面だけ r 倍にしたときの破れの閾値 r*∞ を二分法で。
使い方: rstar2.py N q Ly m k β1,β2,...  （m=-1 で全部の行が領域）"""
import sys,os,numpy as np
from col import hat
from asym import rhos,steps
N,q,Ly,m,k=map(int,sys.argv[1:6]);m=2**Ly-1 if m<0 else m
def mixed(b,r):
    import gc;gc.collect()
    lam,out=rhos(N,q,Ly,m,k,hat(N,b),hat(N,b*r),ne=3);lo,hi=steps(out,k*Ly,0)
    return lo[0]*hi[0]<0 and min(-lo[0],hi[0])>1e-6*max(-lo[0],hi[0]),lam[1]/lam[0],min(-lo[0],hi[0])/max(-lo[0],hi[0])
for b in map(float,sys.argv[6].split(',')):
    t1=mixed(b,1.)
    if t1[0]:print(f"Z{N} q={q} Ly={Ly} m={m:0{Ly}b} k={k} β={b}: **both signs at r=1 (isotropic)** μ1={t1[1]:.4f} ratio={t1[2]:.2e}",flush=True);continue
    lo,hi=0.03,1.
    if not mixed(b,lo)[0]:print(f"Z{N} q={q} Ly={Ly} m={m:0{Ly}b} k={k} β={b}: one sign even at r=0.03",flush=True);continue
    for _ in range(9):
        mid=(lo*hi)**.5
        if mixed(b,mid)[0]:lo=mid
        else:hi=mid
    print(f"Z{N} q={q} Ly={Ly} m={m:0{Ly}b} k={k} β={b}: r*={lo:.3f}  (isotropic mu1={t1[1]:.4f})",flush=True)
