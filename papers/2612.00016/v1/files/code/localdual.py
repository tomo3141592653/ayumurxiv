"""局所の双対の証明書を探す（Type II なしの世界）。
送り手 x ∈ S ごとに、x を最低の送り手とする局所不等式 (区間 [x+lo, x+hi] ≥ v、x+req ⊂ S が条件) の重み y を、
S ∩ [x−R, x+R] の並びだけで決める。
  (需要)  各 x: Σ y·v ≥ 2
  (被覆)  各高さ h: h を含む不等式の重みの和 ≤ 1（h を含みうる送り手の並びの全部で）
が解ければ、どんな長さの S でも Σ_{[min S−5, max S−1]} c ≥ 2|S|（Hall）が出る。
python3 localdual.py R [--pair8] [--run3] ..."""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
R=int(sys.argv[1]); opts=set(a[2:].split('=')[0] for a in sys.argv[2:])
KV0=dict(a[2:].split('=') for a in sys.argv[2:] if '=' in a)
INEQ=[('I1',-5,-1,float(KV0.get('i1v',4)),())]+([] if 'noRD' in opts else [('R4',-4,-1,2,()),('D',-2,-2,1,())])+[
      ('p1',-4,0,4,(1,)),('p2',-4,1,4,(2,)),('p3',-4,2,4,(3,)),('p4',-5,3,4,(4,))]
if 'noP' in opts: INEQ=[i for i in INEQ if i[0] not in ('p1','p2','p3','p4')]
# 補題 T（[x, x+2] ≥ 1）は最上の高さ max S を使うので Hall の区間 [min S−5, max S−1] からはみ出す。入れない
KV=dict(a[2:].split('=') for a in sys.argv[2:] if '=' in a)
PV=[float(v) for v in KV.get('pv','8,8,8').split(',')]
if 'pair8' in opts: INEQ+=[('q1',-5,0,PV[0],(1,)),('q2',-5,1,PV[1],(2,)),('q3',-5,2,PV[2],(3,))]
if 'run3' in opts: INEQ+=[('r3',int(dict(a[2:].split('=') for a in sys.argv[2:] if '=' in a).get('r3lo',-5)),int(dict(a[2:].split('=') for a in sys.argv[2:] if '=' in a).get('r3hi',1)),int(dict(a[2:].split('=') for a in sys.argv[2:] if '=' in a).get('r3v',12)),(1,2))]
if 'r3Lv' in KV: INEQ+=[('r3L',-5,1,float(KV['r3Lv']),(1,2))]   # (C) を x−1 ∈ S の並びだけ別の値で使う
if 'q4' in opts: INEQ+=[('q4',-5,3,float(KV.get('q4v',8)),(4,))]
if 'tri' in opts:   # 幅 4 以内の三人の群 x+G ⊂ S ⇒ Σ_{x−5}^{x+max G−1} ≥ tv
    tv=float(KV.get('tv',12))
    for G in [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]:
        if G==(1,2) and 'run3' in opts: continue
        nm='t'+''.join(map(str,G)); INEQ.append((nm,-5,max(G)-1,float(KV.get(nm+'v',tv)),G))   # 形ごとの値は --t24v=11 のように上書き
offs=[o for o in range(-R,R+1) if o!=0]
pats=list(range(1<<len(offs)))
def inS(pat,o): return o==0 or (pat>>offs.index(o))&1
var={}
for p in pats:
    for k,(nm,lo,hi,v,req) in enumerate(INEQ):
        if 'q1noL' in opts and nm=='q1' and inS(p,-1): continue   # (B₁) を x−1 ∉ S の並びだけで使う（I1 の留保を避ける）
        if 'allnoL' in opts and nm!='I1' and inS(p,-1): continue   # 組・三つ組を全部 x−1 ∉ S の並びに限る
        if nm.endswith('L') and not inS(p,-1): continue   # 名前が L で終わる不等式は x−1 ∈ S の並びだけ
        if nm in KV0.get('noL','').split(',') and inS(p,-1): continue   # --noL=q1,q3 の形で個別に x−1 ∉ S の並びに限る
        if nm in KV0.get('noMid','').split(',') and nm[0]=='q' and any(inS(p,o) for o in range(1,int(nm[1:]))): continue   # --noMid=q2,q3,q4: 差 g の組を間に S が無い並びだけで使う
        if nm=='r3' and 'r3low' in KV0 and any(inS(p,-j) for j in range(1,int(KV0['r3low'])+1)): continue   # --r3low=k: (C) を x−1..x−k に S が無い並びだけで使う
        if all(abs(o)<=R and inS(p,o) for o in req): var[(p,k)]=len(var)
ny=len(var)
share={}
for (p,k),i in list(var.items()):
    for o in (0,)+tuple(INEQ[k][4]):
        share[(p,k,o)]=ny+len(share)
nv=ny+len(share)+1; TV=nv-1; print('変数',nv)
# 被覆: 高さ 0 を見る。送り手 x ∈ [−HI, −LO]（x+lo ≤ 0 ≤ x+hi）。並びは S ∩ [xmin−R, xmax+R]
LO=min(i[1] for i in INEQ); HI=max(i[2] for i in INEQ)
xs=list(range(-HI,-LO+1)); base=xs[0]-R; width=xs[-1]+R-base+1
rows=[]; 
for m in range(1<<width):
    Sset={base+i for i in range(width) if m>>i&1}
    row={}
    for x in xs:
        if x not in Sset: continue
        p=0
        for j,o in enumerate(offs):
            if x+o in Sset: p|=1<<j
        for k,(nm,lo,hi,v,req) in enumerate(INEQ):
            if (p,k) in var and x+lo<=0<=x+hi:
                w=float(KV0['r3xw']) if (nm=='r3' and 'r3xw' in KV0 and x+hi==0) else 1   # --r3xw=λ: (C) の最上の高さ（r3hi）を重み λ で数える
                row[var[(p,k)]]=row.get(var[(p,k)],0)+w
    if row: rows.append(tuple(sorted(row.items())))
rows=list(set(rows)); print('被覆の行',len(rows))
# 分け前 ≤ y·v
cap=[]
for (p,k),i in var.items():
    r={i:-INEQ[k][3]}
    for o in (0,)+tuple(INEQ[k][4]): r[share[(p,k,o)]]=1
    cap.append(r)
# 需要: 送り手 0 の周り [−4−R, R] の並びごとに、0 を含む不等式（錨 −o、o ∈ 送り手の差）の分け前の和 ≥ 2
dem=set()
w2=list(range(-4-R,R+1))
for m in range(1<<len(w2)):
    Sset={w2[i] for i in range(len(w2)) if m>>i&1}
    if 0 not in Sset: continue
    row={}
    for a in range(-4,1):
        if a not in Sset: continue
        p=0
        for j,o in enumerate(offs):
            if a+o in Sset: p|=1<<j
        for k,(nm,lo,hi,v,req) in enumerate(INEQ):
            if (p,k) in var and (-a==0 or -a in req):
                row[share[(p,k,-a)]]=1
    dem.add(tuple(sorted(row.items())))
dem=list(dem); print('需要の行',len(dem))
A=lil_matrix((len(rows)+len(cap)+len(dem),nv)); b=[]
for i,r in enumerate(rows):
    for j,v in r: A[i,j]=v
    b.append(1)
for i,r in enumerate(cap):
    for j,v in r.items(): A[len(rows)+i,j]=v
    b.append(0)
for i,r in enumerate(dem):
    for j,v in r: A[len(rows)+len(cap)+i,j]=-v
    A[len(rows)+len(cap)+i,TV]=1
    b.append(0)
cobj=np.zeros(nv); cobj[TV]=-1
res=linprog(cobj,A_ub=A.tocsr(),b_ub=np.array(b),bounds=[(0,None)]*(nv-1)+[(0,3)],method='highs')
print('結果',res.status,res.message,'送り手あたりの最小 t =',-res.fun if res.status==0 else None)
if res.status==0:
    import json
    sol={f'{p}:{INEQ[k][0]}':res.x[i] for (p,k),i in var.items() if res.x[i]>1e-9}
    print('使った重みの数',len(sol))
    sh={f'{p}:{INEQ[k][0]}:{o}':res.x[i] for (p,k,o),i in share.items() if res.x[i]>1e-12}
    json.dump({'R':R,'offs':offs,'ineq':INEQ,'y':sol,'share':sh},open(f'localdual_R{R}_'+'_'.join(a[2:].replace(',','-') for a in sys.argv[2:])+'.json','w'))
