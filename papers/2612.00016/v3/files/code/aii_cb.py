"""(C_½) Case B の (a-ii) 枠（(d, d′) に x の下り）: aii_w2.py の尾の列挙に、W₂ の要求の代わりに Case B の条件を入れたもの。
尾（full: f_x .. d′+2 の x 基準の高さ r）ごとに、
 - Case B: W か尾の中の x の時刻 q（d′ より前）で R = −1 − Σ_{[q, d′)} r ≥ CBR となるものがある（s₂ = q、d′ 以後の和 R）。
 - EAPW=1: さらに e = τ₀+1 が A で払われる — t₁（e の後の最初の x+1 → x+2 の上り、尾の中にある場合だけ）の証人
   q′（x の時刻、Σ_{[q′, t₁)} r = −1）が W か尾の中にある。t₁ が d′ より後のときは数えない（未対応、件数を出す）。
単位: bc_auto（W と s′ より前）+ 尾の x 以下の下り eu + 往復と尾の x+1 の下り（kk + cu、bc_auto が W2='none' で足す）。
目標: e 無払い 14、e が A 払い 16（帯 [x−5, x+1]、(C_½) で x+2 は e の ½·4 か ½·1）。
python3 aii_cb.py "W の L 番号" k UMAX 目標"""
import sys, itertools, os
Wk=[int(a) for a in sys.argv[1].split()]; K=int(sys.argv[2]); UMAX=int(sys.argv[3]); TARGET=int(sys.argv[4])
CBR=int(os.environ.get('CBR','4')); EAPW=os.environ.get('EAPW')=='1'
os.environ['W2']='none'
sys.argv=['bc_auto.py','8','9','b' if K>0 else 'c','--dprime','--aii']
import bc_auto as B
import tails_aii_gen as TG
area=sum(k-1 for k in Wk); V=area-1-3*K
tails=TG.tails(K, UMAX, V)
worst=None; ncb=0; nlate=0
for full in tails:
    o=len(Wk)
    Ls=list(Wk[:-1])+[Wk[-1]]+[-r for r in full]   # aii_w2 と同じ並べ方（W の最後の L₁ の後に尾）
    T=len(Ls); dpi=len(full)-3; dp=o+dpi
    rel=[-v for v in Ls]                           # x 基準
    xs=[q for q in range(dp) if rel[q]==0]
    if not any(-1-sum(rel[q:dp])>=CBR for q in xs): continue
    if EAPW:
        tau=next(i for i in range(o,T-1) if rel[i]==1 and rel[i+1]==2); e=tau+1
        t1=next((i for i in range(e+1,T-1) if rel[i]==1 and rel[i+1]==2),None)
        if t1 is None or t1>=dp: nlate+=1; continue
        if not any(rel[q]==0 and sum(rel[q:t1])==-1 for q in range(t1)): continue
    ncb+=1
    t2=sum(full[i]+2 for i in range(2*K, dpi)); t3=sum(full[i]+3 for i in range(2*K, dpi))
    cu=sum(1 for i in range(2*K+1, dpi) if full[i]==1 and full[i+1]==0)
    D=o+2*K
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
        B.K_NEED=TARGET-eu; B.EXTRA=er; B.TAILW2=(t2,t3,cu)
        res=B.analyse(tuple(Wk))
        tot=(res[0] if res else 99)+eu
        if worst is None or tot<worst[0]: worst=(tot,full,combo,res)
print('W', ' '.join(map(str,Wk)), 'k', K, '尾', len(tails), 'Case B の尾', ncb, 't₁ が d′ 以後', nlate, '最小', worst[0] if worst else None, '尾', worst[1] if worst else None, flush=True)
