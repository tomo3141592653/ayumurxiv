"""均等割り FS(5) の取り分が小さい Type I を並べる: 取り分、窓の c′、cov、近くの送り手。python3 fsdetail.py file ..."""
import sys
from fractions import Fraction as Fr
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
rows=[]
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    T1=set();T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: (T1 if d+1<n and w[d+1]=='+' else T2).add(u[d])
    c=lambda h:4*tab[h][0]+tab[h][1] if h in tab else 0
    cp=lambda h:c(h)-2*((h-1) in T2)
    cov=lambda h:sum(1 for P in range(h+1,h+6) if P in T1)
    for P in T1:
        s=sum(Fr(cp(h),cov(h)) for h in range(P-5,P))
        rows.append((s,len(w),[cp(h) for h in range(P-5,P)],[cov(h) for h in range(P-5,P)],''.join('I' if x in T1 else ('2' if x in T2 else '.') for x in range(P-9,P+5))))
for f in args:
    for line in open(f):
        x=line.split(); wd=x[-1] if x else ''
        if set(wd)<=set("+-") and len(wd)>3: check(wd)
rows.sort()
for r in rows[:15]: print(float(r[0]),'len',r[1],"c′(P−5..P−1)",r[2],'cov',r[3],'送り手(P−9..P+4)',r[4])
import collections
print('cov の最大の分布',collections.Counter(max(r[3]) for r in rows))
