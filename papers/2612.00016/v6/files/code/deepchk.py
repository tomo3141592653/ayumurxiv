"""補題（深い谷）の確認: Type I の 2 回払う下り（高さ P = p+1）の t₁ の証人（高さ P−2、最も遅い・最も早い両方）の窓が P−6 まで届くなら Σ_{h=P−5}^{P−1} c(h) ≥ 4。
あわせて補題 F: 証人の窓の中の高さ ≤ q−3 の下りは 2 回払われない。python3 deepchk.py exh N / file ..."""
import sys, itertools
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
st={'deep':0,'bad':0,'Fdowns':0,'Fbad':0}; ex=[]
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    # 補題 F: すべての上り・すべての証人
    for t in range(n):
        if w[t]!='+': continue
        q=u[t]; h=q-1
        for s in range(t):
            if u[s]==h and P[t]-P[s]-(t-s)*h==-1:
                for i in range(s,t):
                    if w[i]=='-' and u[i]<=q-3:
                        st['Fdowns']+=1
                        if cnt[i]>=2: st['Fbad']+=1; ex.append(('F',w,t,s,i))
    for d in range(n):
        if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+':
            Q=u[d]; t=d+1; h=Q-2
            for s in range(t):
                if u[s]==h and P[t]-P[s]-(t-s)*h==-1:
                    if min(u[s:t])<=Q-6:
                        st['deep']+=1
                        if sum(c(x) for x in range(Q-5,Q))<4: st['bad']+=1; ex.append(('deep',w,d,s))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
        print(n,st,flush=True)
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and 3<len(wd)<=300: check(wd)
    print(st)
print(ex[:2])
