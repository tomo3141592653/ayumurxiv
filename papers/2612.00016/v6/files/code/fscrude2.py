"""均等割りの取り分 ≥ 2 の粗い十分条件をデータで試す。
 (a) Σ_{P−5}^{P−1} c′ ≥ 2·max cov
 (b) Σ_{P−5}^{P−1} c′ ≥ 2·(窓の上の Type I の数 = [P−4, P+4] の Type I)
 (c) Σ_{P−5}^{P−1} c′ ≥ 2·(P と同じ高さを一つでも狙う Type I の数 = [P−4, P+4])… (b) と同じ
 (d) 各 Type I で Σ c′ ≥ 2·([P−4,P] の Type I の数)
python3 fscrude.py exh N / file ..."""
import sys, itertools, os
A,B=map(int,os.environ.get('WIN','-5,-1').split(','))
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
st={'a':[0,0,None],'b':[0,0,None],'d':[0,0,None]}
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    cp=lambda h:c(h)-2*((h-1) in T2)
    cov=lambda h:sum(1 for P in range(h-B,h-A+1) if P in T1)
    for P in T1:
        S=sum(cp(h) for h in range(P+A,P+B+1))
        for k,need in (('a',2*max(cov(h) for h in range(P+A,P+B+1))),('b',2*sum(1 for x in range(P+A-B,P+B-A+1) if x in T1)),('d',2*sum(1 for x in range(P-4,P+1) if x in T1))):
            st[k][0]+=1
            if S<need: st[k][1]+=1; st[k][2]=st[k][2] or (len(w),P,S,need)
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            x=line.split(); wd=x[-1] if x else ''
            if set(wd)<=set("+-") and len(wd)>3: check(wd)
for k,v in st.items(): print(k,'全',v[0],'破れ',v[1],'例',v[2])
