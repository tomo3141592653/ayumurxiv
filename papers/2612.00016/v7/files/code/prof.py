"""語の高さごとの (D₀, D₁, D₂) と、2回払う下り・払われない下りの時刻を出す。 python3 prof.py 語 ..."""
import sys, collections
def prof(w):
    n=len(w);u=[0];P=[0]
    for c in w: P.append(P[-1]+u[-1]); u.append(u[-1]+(1 if c=='+' else -1))
    cnt=[0]*n; W=0
    for t in range(n):
        if w[t]!='+':continue
        q=u[t];h=q-1
        smin=next((s for s in range(t) if u[s]==h and P[t]-P[s]-(t-s)*h==-1),None)
        if smin is None:continue
        W+=1
        a=next((d for d in range(t-1,-1,-1) if w[d]=='-' and u[d]==q+1),None)
        if a is not None: cnt[a]+=1;continue
        b=next(d for d in range(smin,t) if w[d]=='-' and u[d]==q-1); cnt[b]+=1
    tab=collections.defaultdict(lambda:[0,0,0])
    for i in range(n):
        if w[i]=='-': tab[u[i]][cnt[i]]+=1
    return u,cnt,W,tab
if __name__ == "__main__":
  for w in sys.argv[1:]:
    u,cnt,W,tab=prof(w)
    print(w,"W",W,"D",w.count('-'))
    for h in sorted(tab,reverse=True): print(f"  {h:3d}",tab[h], [i for i in range(len(w)) if w[i]=='-' and u[i]==h])
