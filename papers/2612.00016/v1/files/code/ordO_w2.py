"""(C) Case A (b) の順序 O（d < d′ < τ、T₁ = τ）: ordO_combo.py に W₂ の要求を足したもの（aii_w2.py と同じ作り）。
[d′, τ) は L₂ 基準 ≥ 5、L₃ 基準 ≥ 7（d′+2 の後の谷の下り ≤ 4 本）。d′+2 の後に谷が要る尾（ext ≥ 1）は x+1 の下りがもう 1 本。
元の説明: (a-ii): aii_combo.py に W₂ の要求を足したもの。尾（tails_aii_gen）を全部並べ、尾ごとに
[d, d′) の L₂・L₃ 基準の和と、尾の中の x+1 からの下り（d′ を除く、(C) の単位）を bc_auto に渡す。
目標は W₂ 両方払いで 13、片方で 10（尾の x 以下の下りの単位 eu を引いて bc_auto の K_NEED に）。
python3 aii_w2.py "W の L 番号" k UMAX 目標   （環境変数 W2 = both / e0 / e1）
"""
import sys, itertools, os
Wk=[int(a) for a in sys.argv[1].split()]; K=int(sys.argv[2]); UMAX=int(sys.argv[3]); TARGET=int(sys.argv[4])
sys.argv=['bc_auto.py','8','9','b' if K>0 else 'c','--dprime','--aii']
import bc_auto as B
import tails_ordO_gen as TG
area=sum(k-1 for k in Wk); V=area-1-3*K
tails=TG.tails(K, UMAX, V)
print('W', ' '.join(map(str,Wk)), 'k', K, 'v', V, '尾の数', len(tails), flush=True)
worst=None
for full, ext in tails:
    if ext > 4: print("ext > 4 の尾（別扱い）", full, ext); continue
    n=len(Wk)-1
    Ls=list(Wk[:-1])+[Wk[-1]]+[-r for r in full]
    T=len(Ls); o=len(Wk)
    D=o+2*K
    dpi=len(full)-3; dp=o+dpi
    t2=sum(full[i]+2 for i in range(2*K, dpi)); t3=sum(full[i]+3 for i in range(2*K, dpi))
    cu=sum(1 for i in range(0, dpi) if full[i]==1 and full[i+1]==0) - K + (1 if ext else 0)   # k の往復の分は e の kk で数える
    tdowns=[i for i in range(o,T-3) if Ls[i+1]==Ls[i]+1 and Ls[i]>=0 and i!=D]
    opts=[]
    for i in tdowns:
        h=Ls[i]; base=h+2
        r=next(q for q in range(i+1,T-1) if Ls[q]==h+1 and Ls[q+1]==h)
        inner=any(Ls[s]==base and sum(base-Ls[q] for q in range(s,r))==-1 for s in range(0,r))
        S=1+sum(base-Ls[q] for q in range(0,r))
        Aopt=[(1,[])] if inner else ([(1,[(base,S)])] if base<=7 else [(1,[])])
        o2=Aopt if inner else [(4,[])]+Aopt
        if K==0 and h==1:
            o2=o2+[(1,[])]
            if Ls[i+2]==h: o2=o2+[(0,a[1]) for a in Aopt]
        opts.append(o2)
    for combo in itertools.product(*opts):
        eu=sum(c[0] for c in combo); er=[q for c in combo for q in c[1]]
        B.K_NEED=TARGET-eu-ext
        B.EXTRA=er
        B.TAILW2=(t2+5,t3+7,cu)
        res=B.analyse(tuple(Wk))
        tot=(res[0] if res else 99)+eu+ext
        if worst is None or tot<worst[0]: worst=(tot,full,combo,res,(t2,t3,cu))
print('最小', worst[0] if worst else None, '尾', worst[1] if worst else None, '和と x+1 の下り', worst[4] if worst else None, flush=True)
