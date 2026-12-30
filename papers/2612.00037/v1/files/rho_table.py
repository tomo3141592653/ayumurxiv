"""端の形 G（k 列、幅1）ごとの ρ_n(G)=⟨端 G,ψ_n⟩/⟨端 G,ψ_0⟩ を全部出し、1マス足す歩みの増分を並べる。
帯の極限で D ≈ (λ1/λ0)^ℓ·Δρ_1(左)·Δρ_1(右) なので、増分の符号が両方あれば破れ。
使い方: DEP=d rho_table.py β r1,r2,… [k] [Ly]（幅 Ly のときは中は全部埋まった列 m=2^Ly−1、G の添字は x·Ly+y）"""
import os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # asym.py, col.py, exact.py are from ayumuRxiv:2612.00028v3
from asym import rhos
from col import hat
b=float(sys.argv[1]);k=int(sys.argv[3]) if len(sys.argv)>3 else 3
Ly=int(sys.argv[4]) if len(sys.argv)>4 else 1;nb=k*Ly
for r in map(float,sys.argv[2].split(',')):
    lam,out=rhos(6,3,Ly,2**Ly-1,k,hat(6,b),hat(6,b*r),ne=3)
    print(f"DEP={os.environ.get('DEP','1')} β={b} r={r} λ1/λ0={lam[1]/lam[0]:.5f} λ2/λ0={lam[2]/lam[0]:.5f}")
    for G in sorted(out,key=lambda g:(bin(g).count('1'),g)):
        steps=" ".join(f"+{x}:{out[G|1<<x][0]-out[G][0]:+.2e}" for x in range(nb) if not G>>x&1)
        print(f"  G={G:0{nb}b}（右端の列が x=0 の外側）ρ1={out[G][0]:+.4f} ρ2={out[G][1]:+.4f}   ρ1 の増分 {steps}\n    ρ2 の増分 "+" ".join(f"+{x}:{out[G|1<<x][1]-out[G][1]:+.2e}" for x in range(nb) if not G>>x&1)+"")
