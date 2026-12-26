"""2回払う下りの Type ごとの近くの単位を調べる。python3 typelem.py exh N / file 語のファイル..."""
import sys, itertools, collections
sys.argv_saved=sys.argv; sys.argv=['x']
from prof import prof
sys.argv=sys.argv_saved
def check(w):
    u,cnt,W,tab=prof(w)
    n=len(w); bad=[]
    for d in range(n):
        if w[d]!='-' or cnt[d]!=2: continue
        p=u[d]
        typ="I" if d+1<n and w[d+1]=='+' else "II"
        nd=lambda h: tab[h][0]+tab[h][1] if h in tab else 0
        if typ=="I" and nd(p-2)+nd(p-3)==0: bad.append(("P1",d,p))
        if typ=="II" and nd(p+1)<2: bad.append(("P2",d,p))
    return bad
if sys.argv[1]=="exh":
    for n in range(1,int(sys.argv[2])+1):
        c=collections.Counter(); ex={}
        for tup in itertools.product("+-",repeat=n):
            w="".join(tup)
            for b in check(w): c[b[0]]+=1; ex.setdefault(b[0],w)
        print(n,dict(c),ex,flush=True)
else:
    for f in sys.argv[2:]:
        for line in open(f):
            w=line.split()[-1]
            if set(w)<=set("+-") and len(w)>3: print(f,len(w),check(w))
