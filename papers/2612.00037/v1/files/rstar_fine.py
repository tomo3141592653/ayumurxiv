"""帯の極限の見積もり（節3.3の判定: 主モードの増分が両符号で、小さいほうが大きいほうの 1e-6 倍を超える）を、
確定した点と同じ β で細かく二分する（浮動小数）。使い方: DEP=d rstar_fine.py w k β lo hi 回数"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from asym import rhos,steps
from col import hat
w,k=int(sys.argv[1]),int(sys.argv[2]);b,lo,hi=map(float,sys.argv[3:6]);n=int(sys.argv[6])
def mixed(r):
    lam,out=rhos(6,3,w,2**w-1,k,hat(6,b),hat(6,b*r),ne=3);a,c=steps(out,k*w,0)
    return a[0]*c[0]<0 and min(-a[0],c[0])>1e-6*max(-a[0],c[0])
assert mixed(lo) and not mixed(hi)
for _ in range(n):
    m=(lo+hi)/2
    if mixed(m): lo=m
    else: hi=m
print(f"DEP={os.environ.get('DEP')} w={w} k={k} β={b}: r̂∈({lo:.6f},{hi:.6f}]",flush=True)
