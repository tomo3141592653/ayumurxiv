"""I1 の強め（データ、続き）: Type I の x（Type II なし [x−6, x−1]）で、d_x より前に x−1 からの下りがあるか（m₋ = その個数）と
D₂ の位置で分け、d_x 以前の単位 E の最小。x−1 ∈ T₁ かどうかも分ける。"""
import glob, collections
from prof import prof
seen=set(); mn=collections.defaultdict(lambda:99); cn=collections.Counter()
for f in glob.glob('*.txt'):
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    val=lambda d:4 if cnt[d]==0 else (1 if cnt[d]==1 else 0)
    downs=[d for d in range(n) if w[d]=='-']
    for x,dx in T1.items():
        if any(x-6<=q<=x-1 for q in T2): continue
        m1=sum(1 for d in downs if d<dx and u[d]==x-1)
        E=sum(val(d) for d in downs if d<=dx and x-5<=u[d]<=x-1)
        k=(min(m1,3),'x−1∈T1' if x-1 in T1 else '-')
        mn[k]=min(mn[k],E); cn[k]+=1
for k in sorted(mn): print(k,"件",cn[k],"E min",mn[k])
