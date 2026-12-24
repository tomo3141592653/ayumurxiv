"""s′ より前を L 番号の列で手で与えて、Σ_{x−5}^{x} c と各高さの払われ方を見る。
python3 trypre.py x "前の L 番号（最後は 2）" "W の L 番号" "尾（x 基準）" """
import sys
from prof import prof
x=int(sys.argv[1]); pre=[int(v) for v in sys.argv[2].split()]; Wk=[int(v) for v in sys.argv[3].split()]; tail=[int(v) for v in sys.argv[4].split()]
u=[x-k for k in pre]+[x-k for k in Wk]+[x+t for t in tail]
w=''.join('+' if b>a else '-' for a,b in zip(u,u[1:]))
uu,cnt,W,tab=prof(w); n=len(w); x=x-u[0]
s0=len(pre)
T1={};T2=set()
for d in range(n):
    if w[d]=='-' and cnt[d]==2:
        if d+1<n and w[d+1]=='+': T1[uu[d]]=d
        else: T2.add(uu[d])
print("語",w)
print("x∈T1",x in T1,"x+1∈T1",x+1 in T1,"T2",sorted(T2))
tot=0
for d in range(n):
    if w[d]=='-' and x-5<=uu[d]<=x:
        c=4 if cnt[d]==0 else (1 if cnt[d]==1 else 0); tot+=c
        print(f"  t={d:3d} {'前' if d<s0-1 else ('W' if d<s0+len(Wk)-1 else '尾')} L{x-uu[d]} 払い{cnt[d]} 単位{c}")
print("合計",tot)
