"""定数 c ごとの局所化の余裕。W ≤ cD ⇔ (2−c)D₂ ≤ cD₀ + (c−1)D₁。整数にして a·D₂ ≤ b0·D₀ + b1·D₁。
送り先 R(−4,−1;1,1) と R(−5,−1;1,1) で、単独と 2 人以上の区間の Hall の余裕（需要に対する比）の最小。python3 csweep.py exh N / file ..."""
import sys, itertools
from fractions import Fraction as Fr
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
CS={'4/3':(2,4,1),'7/5':(3,7,2),'10/7':(4,10,3),'3/2':(1,3,1)}
RULES={'R(-4,-1;1,1)':((-4,-1),(1,1)),'R(-5,-1;1,1)':((-5,-1),(1,1))}
res={}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T=[]
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: T.append(('I' if d+1<n and w[d+1]=='+' else 'II',u[d]))
    if not T: return
    for cn,(a,b0,b1) in CS.items():
        c=lambda h:b0*tab[h][0]+b1*tab[h][1] if h in tab else 0
        for rn,(r1,r2) in RULES.items():
            iv=[(P+(r1 if t=='I' else r2)[0],P+(r1 if t=='I' else r2)[1]) for t,P in T]
            lo=min(x for x,y in iv); hi=max(y for x,y in iv)
            for x in range(lo,hi+1):
                cap=0
                for y in range(x,hi+1):
                    cap+=c(y)
                    k=sum(1 for p,q in iv if x<=p and q<=y)
                    if k==0: continue
                    key=(cn,rn,'単独' if k==1 else '2人以上')
                    r=Fr(cap,a*k)
                    if key not in res or r<res[key][0]: res[key]=(r,len(w))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and 3<len(wd)<=400: check(wd)
for k in sorted(res): print(k,'容量/需要の最小',float(res[k][0]),'len',res[k][1])
