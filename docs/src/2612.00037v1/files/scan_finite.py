"""有限の長さの帯で D の符号を、主モードだけでなく ne 個のモードの和で見積もる（浮動小数点、ふるい分け用）。
D(d) ≈ Σ_n (λ_n/λ_0)^(d) ΔL_n ΔR_n（1次の項。ΔL_n=ρ_n(G+x)−ρ_n(G)）。端の形 G は k 列、左右とも全部の歩み。
d は中ほどの列の数。小さい d では ne 個より先のモードが効くので、(λ_ne/λ_0)^d が残りの和より十分小さい d だけを見る。
負になる (d, 左の歩み, 右の歩み) の最良を出す。確定は strip_exact.py で。
使い方: DEP=2 scan_finite.py Ly k β r1,r2,... [ne] [dmax]"""
import os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # asym.py, col.py, exact.py are from ayumuRxiv:2612.00028v3
from asym import rhos
from col import hat
Ly,k=int(sys.argv[1]),int(sys.argv[2]);b=float(sys.argv[3]);ne=int(sys.argv[5]) if len(sys.argv)>5 else 7;dmax=int(sys.argv[6]) if len(sys.argv)>6 else 300
m=2**Ly-1;nb=k*Ly;SHOW={int(x) for x in os.environ.get('SHOW','').split(',') if x}   # SHOW=30,40 でその d の最良の組を出す
for r in map(float,sys.argv[4].split(',')):
    lam,out=rhos(6,3,Ly,m,k,hat(6,b),hat(6,b*r),ne=ne);mu=lam[1:]/lam[0]
    st=[(G,x,out[G|1<<x]-out[G]) for G in out for x in range(nb) if not G>>x&1]
    A=np.array([s[2] for s in st])                       # 歩み × モード
    best=(0,None)
    dmin=None
    for d in range(1,dmax+1):
        tail=(mu[-1]/mu[0])**d                            # 切り捨てたモードの大きさの目安（第1モードとの比）
        w=(mu/mu[0])**d;M=(A*w)@A.T                      # D(d)/(λ1/λ0)^d。割らないと d≈300〜450 で 1e-308 を下回って 0 に潰れる
        scale=np.abs(A).max()**2*tail
        i,j=np.unravel_index(np.argmin(M),M.shape);v=M[i,j]
        if v<0 and -v>10*scale:
            rel=v/np.abs(A[i]*A[j]*w).sum()
            if dmin is None:dmin=d
            if rel<best[0]:best=(rel,(d,st[i][:2],st[j][:2]))
            if d in SHOW:print(f"   r={r} d={d}: min D/(λ1/λ0)^d={v:.3e} (truncation {scale:.1e}) rel={rel:.2e} left G={st[i][0]:0{nb}b}+{st[i][1]} right G={st[j][0]:0{nb}b}+{st[j][1]}",flush=True)
    print(f"DEP={os.environ.get('DEP','1')} Ly={Ly} k={k} β={b} r={r}: λ/λ0={np.round(mu[:3],5)}  "
          +(f"negative from d={dmin}, deepest D/Σ|terms|={best[0]:.2e} at d={best[1][0]} left G={best[1][1][0]:0{nb}b}+{best[1][1][1]} right G={best[1][2][0]:0{nb}b}+{best[1][2][1]}" if dmin else "no negative (beyond truncation)"),flush=True)
