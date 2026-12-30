"""幅2二層（β 固定）で、一番外の列に離れたマスを足す歩み 00000000+0 の ρ1 の増分が、
平らな端を1列のばす歩み 10111111+6 の増分と逆の符号でいられる r の上限を二分法で探す（浮動小数、帯の極限の目安）。
使い方: DEP=2 outer_flip.py β r_lo r_hi 回数"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # asym.py, col.py, exact.py are from ayumuRxiv:2612.00028v3
from asym import rhos
from col import hat
b,lo,hi,n=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
def prod(r):
    lam,out=rhos(6,3,2,3,4,hat(6,b),hat(6,b*r),ne=3)
    a=out[1][0]-out[0][0];e=out[255][0]-out[0b10111111][0]
    print(f"r={r:.6f} λ1/λ0={lam[1]/lam[0]:.5f} λ2/λ0={lam[2]/lam[0]:.5f} Δρ1(00000000+0)={a:+.3e} Δρ1(10111111+6)={e:+.3e} 積={a*e:+.3e}",flush=True)
    return a*e
for _ in range(n):
    m=(lo+hi)/2
    if prod(m)<0: lo=m
    else: hi=m
print(f"符号が逆でいられる r の上限は ({lo:.6f}, {hi:.6f}]",flush=True)
