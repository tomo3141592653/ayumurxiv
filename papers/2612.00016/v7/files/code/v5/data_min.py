"""第5版 §6.4 の「データ」の列。語の一覧（1行1語、または ledger.tsv の最後の欄）を読み、払いを定義どおりに数えて、9本と (a9) の左辺の最小を出す。
python3 data_min.py ../v4solve/ledger.tsv [ほかの語のファイル…]"""
import sys, numpy as np
F=[("S",(0,),(),-5,-1),("B1o",(0,1),(-1,),-5,0),("B2",(0,2),(1,),-5,1),("B3",(0,3),(1,2),-5,2),("B4",(0,4),(1,2,3),-5,3),
   ("C",(0,1,2),(),-5,1),("f",(-2,-1,0,1),(),-5,0),("q11",(-2,0,1),(-1,),-6,0),("b10",(-3,0,1),(-1,-2),-7,0),("a9",(-2,0,1),(-1,),-5,0)]
def score(w):
    n=len(w); u=np.zeros(n+1,dtype=np.int64)
    for i,z in enumerate(w): u[i+1]=u[i]+(1 if z=="+" else -1)
    P=np.concatenate([[0],np.cumsum(u[:n])]); idx=np.arange(n+1); nch=[0]*n; last={} ; downs={}
    for t in range(n):
        q=int(u[t])
        if w[t]=="-": last[q]=t; downs.setdefault(q,[]).append(t); continue
        s=idx[:t]; ok=(u[:t]==q-1)&((P[t]-P[:t])-(t-s)*(q-1)==-1)
        if not ok.any(): continue
        if q+1 in last: nch[last[q+1]]+=1          # A: 直前の q+1 からの下り
        else:
            s0=int(np.argmax(ok)); b=next(i for i in downs.get(q-1,[]) if i>=s0); nch[b]+=1   # B: 最初の証人のあと最初の q−1 からの下り
    T1=set();T2=set();c={}
    for i in range(n):
        if w[i]!="-": continue
        h=int(u[i]); k=nch[i]; assert k<=2
        c[h]=c.get(h,0)+(4,1,0)[k]
        if k==2 and i+1<n: (T1 if w[i+1]=="+" else T2).add(h)
        elif k==2: return None   # 最後の下りが二重払い: 種類が決まらない
    cp=lambda h:c.get(h,0)-2*(h-1 in T2)
    return T1,T2,cp
best={f[0]:(10**9,None) for f in F}; cnt={f[0]:0 for f in F}; nw=0
for fn in sys.argv[1:]:
    for line in open(fn):
        w=line.strip().split(";")[-1].split()[-1] if line.strip() else ""
        if not w or set(w)-set("+-"): continue
        r=score(w)
        if r is None: continue
        nw+=1; T1,T2,cp=r
        for name,R,N,lo,hi in F:
            for p in T1:
                x=p-max(R)
                if all(x+r_ in T1 for r_ in R) and not any(x+r_ in T1 for r_ in N):
                    v=sum(cp(h) for h in range(x+lo,x+hi+1)); cnt[name]+=1
                    if v<best[name][0]: best[name]=(v,(x,w))
print("語",nw)
for name in best: print(name,"実例",cnt[name],"最小",best[name][0],"x =",best[name][1][0] if best[name][1] else None)
with open("data_min_words.txt","w") as g:
    for name in best:
        if best[name][1]: g.write(f"{name} {best[name][0]} x={best[name][1][0]} {best[name][1][1]}\n")
