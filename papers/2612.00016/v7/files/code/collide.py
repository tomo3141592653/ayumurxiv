"""衝突の形: p が Type I の 2 回払う下り、p−2 が Type II の 2 回払う下りで m(p−2)=1。そのときの c(h) = 4D₀+D₁ と D₂ を p−4..p+1 で集計。
python3 collide.py exh N / file ..."""
import sys, itertools, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
def scan(w, out):
    u,cnt,W,tab=prof(w); n=len(w)
    typ={}
    for d in range(n):
        if w[d]=='-' and cnt[d]==2: typ[u[d]]="I" if d+1<n and w[d+1]=='+' else "II"
    c=lambda h: 4*tab[h][0]+tab[h][1] if h in tab else 0
    for p,t in typ.items():
        if t=="I" and typ.get(p-2)=="II" and sum(tab[p-2])==1:
            key=tuple((c(h), 1 if typ.get(h) else 0, typ.get(h,"-")) for h in range(p-4,p+2))
            out[key]+=1; out.setdefault(("例",key),w)
out=collections.Counter()
if args[0]=="exh":
    for n in range(1,int(args[1])+1):
        for tup in itertools.product("+-",repeat=n): scan("".join(tup),out)
else:
    for f in args[1:]:
        for line in open(f):
            w=line.split()[-1]
            if set(w)<=set("+-") and len(w)>3: scan(w,out)
print("並び: 高さ p−4..p+1 の (c, D₂の有無, 型)")
for k,v in sorted(((k,v) for k,v in out.items() if k[0]!="例"), key=lambda x:-x[1])[:15]: print(v,k)
