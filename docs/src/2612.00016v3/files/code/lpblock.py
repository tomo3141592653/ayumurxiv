"""Type II なしの世界で、証明済みの局所不等式だけから (Block′) が出るかを線形計画で確かめる。
群の形 G ⊂ {p..p+4}（p を含む）、左の隣 r ∈ {なし, p−4..p−1}、右の隣 s′ ∈ {なし, p+5..p+9}（G が満杯のときだけ）の全配置で
min Σ_U ω c − 2|G| を解く。使う不等式（c ≥ 0）:
  各 Type I x: (I1) Σ_{x−5}^{x−1} c ≥ 4、(R4) Σ_{x−4}^{x−1} c ≥ 2、(D) c(x−2) ≥ 1
  組 x<y: y=x+1: Σ_{x−4}^{x} ≥ 4、y=x+2: Σ_{x−4}^{x+1} ≥ 4、y=x+3: Σ_{x−4}^{x+2} ≥ 4、y=x+4: Σ_{x−5}^{x+3} ≥ 4
  三段 x,x+1,x+2: c(x)+c(x+1)+c(x+2) ≥ 1（補題 T）
python3 lpblock.py [--no-R4] [--no-pairs] など"""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
use=set(['I1','R4','D','pairs','T'])
for a in sys.argv[1:]:
    if a.startswith('--no-'): use.discard(a[5:])
    elif a.startswith('--'): use.add(a[2:])
worst=[]
for mask in range(16):
    G=[0]+[k for k in range(1,5) if mask>>(k-1)&1]
    full_opts=[True,False] if len(G)>0 else [True]
    for r in [None,-4,-3,-2,-1]:
        for s2 in [None,5,6,7,8,9]:
            T=sorted(set(G+([r] if r is not None else [])+([s2] if s2 is not None else [])))
            lo=min(T)-6; hi=max(T)+1
            H=list(range(lo,hi+1)); idx={h:i for i,h in enumerate(H)}
            A=[];b=[]
            def ge(hs,val):
                row=np.zeros(len(H))
                for h in hs: row[idx[h]]-=1
                A.append(row); b.append(-val)
            for x in T:
                if 'I1' in use: ge(range(x-5,x),4)
                if 'R4' in use: ge(range(x-4,x),2)
                if 'D' in use: ge([x-2],1)
            if 'pairs' in use:
                for x,y in itertools.combinations(T,2):
                    d=y-x
                    if d==1: ge(range(x-4,x+1),4)
                    elif d==2: ge(range(x-4,x+2),4)
                    elif d==3: ge(range(x-4,x+3),4)
                    elif d==4: ge(range(x-5,x+4),4)
            if 'pair8' in use:   # 仮: 差 1〜3 の組の和集合 [x−5, y−1] に 8
                for x,y in itertools.combinations(T,2):
                    if 1<=y-x<=3: ge(range(x-5,y),8)
            if 'tri12' in use:   # 仮: 幅 4 以内の三人の和集合に 12
                for x,y,z in itertools.combinations(T,3):
                    if z-x<=4: ge(range(x-5,z),12)
            if 'run3' in use:
                for x in T:
                    if x+1 in T and x+2 in T: ge(range(x-5,x+2),12)
            if 'T' in use:
                for x in T:
                    if x+1 in T and x+2 in T: ge([x,x+1,x+2],1)
            U=range(-5,max(G))
            cobj=np.zeros(len(H))
            for h in U:
                w=1.0
                if r is not None and h<=r-1: w=0.5
                if s2 is not None and h>=s2-5: w=0.5
                cobj[idx[h]]+=w
            res=linprog(cobj,A_ub=np.array(A),b_ub=np.array(b),bounds=[(0,None)]*len(H),method='highs')
            v=res.fun-2*len(G)
            worst.append((round(v,3),tuple(G),r,s2))
worst.sort(key=lambda x:(x[0],str(x)))
print('使った不等式',sorted(use))
print('最小の余裕（負なら証明済みの不等式だけでは出ない）')
for x in worst[:12]: print(x)
print('負の配置の数',sum(1 for x in worst if x[0]<-1e-9),'/',len(worst))
by={}
for v,G,r,s2 in worst:
    k=G; by.setdefault(k,[]).append((v,r,s2))
print('形ごとの最小（r, s′）')
for k in sorted(by,key=lambda k:(len(k),k)):
    m=min(by[k],key=lambda x:(x[0],str(x))); print(k, m, '負の配置', sum(1 for x in by[k] if x[0]<-1e-9),'/',len(by[k]))
