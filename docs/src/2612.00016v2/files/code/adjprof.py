"""隣り合う Type I（p, p+1）の、高さ p−4..p+2 の (D₀,D₁,D₂) と c を並べる。python3 adjprof.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
rows=[]
def check(w):
    u,cnt,W,tab=prof(w); n=len(w)
    t1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
    t2={u[d] for d in range(n) if w[d]=='-' and cnt[d]==2 and not (d+1<n and w[d+1]=='+')}
    for p in t1:
        if p+1 in t1:
            prof_=[tuple(tab[h]) if h in tab else (0,0,0) for h in range(p-4,p+3)]
            c=[4*a+b for a,b,_ in prof_]
            typ=['I' if h in t1 else ('II' if h in t2 else '.') for h in range(p-4,p+3)]
            rows.append((sum(c[:5]),c,prof_,typ,len(w)))
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): check("".join(tup))
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1] if line.split() else ''
            if set(w)<=set("+-") and len(w)>3: check(w)
rows.sort(key=lambda r:r[0])
seen=set()
for r in rows:
    k=(tuple(r[1]),tuple(r[3]))
    if k in seen: continue
    seen.add(k); print(r[0],"c(p−4..p+2)",r[1],"型",r[3],"len",r[4])
    if len(seen)>=15: break
print("例数",len(rows))
