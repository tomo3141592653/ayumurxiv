"""均等割り（Type II が先に送り先 P+1 から 2 を取り、残りを Type I で等分）: 各高さ h の容量 c(h)（4D₀+D₁）を、h を送り先に含む送り手の数で等分。各送り手の取り分 ≥ 2 か。
送り先は Type I [P+A1, P+B1]、Type II [P+A2, P+B2]（環境変数 R="A1,B1,A2,B2"、既定 -5,-1,1,1）。python3 fairshare.py exh N / file ..."""
import sys, itertools, os
from fractions import Fraction as Fr
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
A1,B1,A2,B2=map(int,os.environ.get('R','-5,-1,1,1').split(','))
worst={'I':(Fr(10**9),None),'II':(Fr(10**9),None)}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T=[]
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: T.append(('I' if d+1<n and w[d+1]=='+' else 'II',u[d]))
    if not T: return
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    iv=[(t,P,(P+A1,P+B1) if t=='I' else (P+A2,P+B2)) for t,P in T]
    cov={}; take={}
    for t,P,(a,b) in iv:
        if t=='II': take[P+1]=take.get(P+1,0)+2
        else:
            for h in range(a,b+1): cov[h]=cov.get(h,0)+1
    for t,P,(a,b) in iv:
        if t=='II':
            s=Fr(min(c(P+1),2)) if take[P+1]<=c(P+1) else Fr(c(P+1)*2,take[P+1])
        else:
            s=sum(Fr(max(0,c(h)-take.get(h,0)),cov[h]) for h in range(a,b+1))
        if s<worst[t][0]: worst[t]=(s,(len(w),P,w if len(w)<=40 else ''))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
for t in worst: print(t,'取り分の最小',float(worst[t][0]),worst[t][1])
