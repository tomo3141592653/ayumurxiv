"""周期的な送り手の並び（周期 P）を輪（長さ N）の上に置き、局所不等式だけで Σc ≥ 2|S| が出るかを見る。
負なら、長い区間ではどんな局所の証明書でも足りない。python3 lpcycle.py Pmax r3v"""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
Pmax=int(sys.argv[1]); r3v=float(sys.argv[2]); q4=float(sys.argv[3]) if len(sys.argv)>3 else 4
PV=[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else [8,8,8]
res_all=[]
for P in range(1,Pmax+1):
    for mask in range(1,1<<P):
        pat=[k for k in range(P) if mask>>k&1]
        if pat[0]!=0: continue
        # 最小周期だけ
        if any(P%d==0 and all(((k+d)%P in pat)==(k in pat) for k in range(P)) for d in range(1,P)): continue
        rep=max(1,-(-20//P)); N=P*rep
        S={k+P*i for i in range(rep) for k in pat}
        A=[];b=[]
        def ge(hs,val):
            row=np.zeros(N)
            for h in hs: row[h%N]-=1
            A.append(row); b.append(-val)
        for x in S:
            ge(range(x-5,x),4); ge(range(x-4,x),2); ge([x-2],1)
            for g,(lo,hi) in {1:(-4,0),2:(-4,1),3:(-4,2),4:(-5,3)}.items():
                if (x+g)%N in S: ge(range(x+lo,x+hi+1),4)
            for g in (1,2,3):
                if (x+g)%N in S: ge(range(x-5,x+g),PV[g-1])
            if (x+4)%N in S: ge(range(x-5,x+4),q4)
            if (x+1)%N in S and (x+2)%N in S: ge(range(x-5,x+2),r3v); ge([x,x+1,x+2],1)
        r=linprog(np.ones(N),A_ub=np.array(A),b_ub=np.array(b),bounds=[(0,None)]*N,method='highs')
        res_all.append(((r.fun-2*len(S))/rep,tuple(pat),P))
res_all.sort()
print('周期ごとの余裕（1周期あたり）最悪:',[(round(v,3),p,P) for v,p,P in res_all[:8]])
