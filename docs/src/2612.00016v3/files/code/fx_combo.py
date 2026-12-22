# f_x < s′ 版（ba_auto --fxpre）。TAILS=tails_ordO_gen（順 O、PLO=4）か tails_aii_gen（(a-ii)）。
# 順 d<d′<τ 版（tails_ordO_gen）。尾の外の h は 1 単位として足す。
"""(a-ii) で緩和に残った W について、尾（tails_aii の生成と同じ条件）を全部並べ、尾の x 以下の下りの払われ方
（無払い 4、A なら証人の要求を s′ 基準で出す、B は k ≥ 1 では無し）まで入れて合計の最小を出す。
python3 aii_combo.py "W の L 番号" k v UMAX"""
import sys, itertools
Wk=[int(a) for a in sys.argv[1].split()]; K=int(sys.argv[2]); V=int(sys.argv[3]); UMAX=int(sys.argv[4]) if len(sys.argv)>4 else 2
sys.argv=['ba_auto.py','8','9','x','--dprime','--aii','--fxpre']
import ba_auto as B
B.KS_ONLY=(K,)
import importlib, os
TG=importlib.import_module(os.environ.get('TAILS','tails_ordO_gen'))
tails=TG.tails(K, UMAX, V)
print('尾の数', len(tails))
worst=None
for item in tails:
    full, ext = item if isinstance(item, tuple) else (item, 0)
    # 時刻: W の添字 0..n（s′ = 0）、続いて尾（f_x から）
    n=len(Wk)-1
    seq=[(1-k) for k in Wk[:-1]] + [None]  # u − x を W では −K、ここでは L 番号で持つ
    # 高さを L 番号（x を 0、x+1 を −1）に揃える
    Ls=list(Wk[:-1])+[Wk[-1]]+[-r for r in full]   # W の最後（L1）のあと f_x（L0）から尾
    T=len(Ls)
    o=len(Wk)  # f_x の位置
    tdowns=[i for i in range(o,T-3) if Ls[i+1]==Ls[i]+1 and Ls[i]>=0]   # x 以下からの下り（d と d′ を除く）
    D=o+2*K   # d
    tdowns=[i for i in tdowns if i!=D]
    opts=[]
    for i in tdowns:
        h=Ls[i]; base=h+2
        r=next(q for q in range(i+1,T-1) if Ls[q]==h+1 and Ls[q+1]==h)
        inner=any(Ls[s]==base and sum(base-Ls[q] for q in range(s,r))==-1 for s in range(0,r))
        S=1+sum(base-Ls[q] for q in range(0,r))
        Aopt=[(1,[])] if inner else ([(1,[(base,S)])] if base<=5 else [(1,[])])
        o2=Aopt if inner else [(4,[])]+Aopt
        if K==0 and h==1:   # k = 0 では x+1 への記録の up が尾の中にあり、L₁ の下りが B で払われうる
            o2=o2+[(1,[])]
            dip = Ls[i+2]==h
            if dip: o2=o2+[(0,a[1]) for a in Aopt]
        opts.append(o2)
    for combo in itertools.product(*opts):
        eu=sum(c[0] for c in combo); er=[q for c in combo for q in c[1]]
        B.K_NEED=8-eu-ext
        B.EXTRA=er
        res=B.analyse(tuple(Wk))
        tot=(res[0] if res else 99)+eu+ext
        if worst is None or tot<worst[0]: worst=(tot,full,combo,res)
print('最小', worst[0], '尾', worst[1], '尾の払われ方', worst[2], 'W', worst[3])
