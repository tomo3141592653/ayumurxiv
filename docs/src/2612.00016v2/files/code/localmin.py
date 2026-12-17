"""局所の型ごとの部分区間の容量の下限をデータから集める（Type II が近くにない所だけ）。
型 = T₁ ∩ [x, x+4]（x ∈ T₁、x からのずれ）。各型と区間 [x+i, x+j]（−6 ≤ i ≤ j ≤ 4）について min Σ c。結果を localmin.json に。"""
import sys, glob, json
sys.argv=['x']
from prof import prof
mn={}; seen=set(); cntp={}
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    for x in T1:
        if any(x-7<=q<=x+5 for q in T2): continue
        pat=tuple(y-x for y in sorted(T1) if x<=y<=x+4)
        cntp[pat]=cntp.get(pat,0)+1
        for i in range(-6,5):
            s=0
            for j in range(i,5):
                s+=c(x+j)
                k=str((pat,i,j)); mn[k]=min(mn.get(k,10**9),s)
json.dump({'min':mn,'count':{str(k):v for k,v in cntp.items()}},open('localmin.json','w'))
for k,v in sorted(cntp.items(),key=lambda kv:-kv[1]): print(k,v)
