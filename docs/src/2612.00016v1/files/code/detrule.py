"""決定的な送り方（4/3 用）を試す。2 回払う下り（高さ p）から 2 単位:
  Type II: p+1 へ 2。
  Type I: c(p−2) ≥ 2 → p−2 へ 2。c(p−2)=1 → p−2 へ 1、残り 1 は c(p−3) ≥ 1 なら p−3、そうでなく c(p−4) ≥ 1 なら p−4、それ以外 p−1。
          c(p−2)=0 → 補題 Q: c(p−3) ≥ 1 かつ c(p−4) ≥ 1 なら p−3 と p−4 へ 1 ずつ、そうでなければ p−3 へ 2。
受け手の高さ h で 受け取り T(h) ≤ c(h) = 4D₀(h)+D₁(h) かを見る。python3 detrule.py exh N / rand 本数 種 / file ..."""
import sys, itertools, random, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
def run(w):
    u,cnt,W,tab=prof(w); n=len(w)
    c=lambda h: 4*tab[h][0]+tab[h][1] if h in tab else 0
    T=collections.Counter(); why={}
    for d in range(n):
        if w[d]!='-' or cnt[d]!=2: continue
        p=u[d]
        if not (d+1<n and w[d+1]=='+'): T[p+1]+=2; r="II"
        elif c(p-2)>=2: T[p-2]+=2; r="I-a"
        elif c(p-2)==1:
            T[p-2]+=1
            if c(p-3)>=1: T[p-3]+=1; r="I-b3"
            elif c(p-4)>=1: T[p-4]+=1; r="I-b4"
            else: T[p-1]+=1; r="I-b1"
        else:
            if c(p-3)>=1 and c(p-4)>=1: T[p-3]+=1; T[p-4]+=1; r="I-c34"
            else: T[p-3]+=2; r="I-c33"
        why[p]=r
    bad=[(h,T[h],c(h)) for h in T if T[h]>c(h)]
    return bad, why
if __name__=="__main__":
    st=collections.Counter(); ex={}
    def go(w):
        bad,why=run(w)
        for r in why.values(): st[r]+=1
        if bad: st["破れ"]+=1; ex.setdefault("破れ",(w,bad,why))
    if args[0]=="exh":
        for n in range(1,int(args[1])+1):
            for tup in itertools.product("+-",repeat=n): go("".join(tup))
            print(n,dict(st),flush=True)
    elif args[0]=="rand":
        random.seed(int(args[2]))
        for k in range(int(args[1])):
            n=random.randint(20,250); p=random.choice([0.55,0.6,0.65,0.7,0.75])
            go("".join("+" if random.random()<p else "-" for _ in range(n)))
    else:
        for f in args[1:]:
            for line in open(f):
                w=line.split()[-1]
                if set(w)<=set("+-") and len(w)>3: go(w)
    print(dict(st)); 
    if ex: w,bad,why=ex["破れ"]; print("例",len(w),w[:200],bad,why)
