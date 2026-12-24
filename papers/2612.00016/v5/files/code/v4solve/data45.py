"""x−4, x, x+1 ∈ S、間に送り手なし。区間 [x−e, x] の和の最小（ledger.tsv）と、x−4 ∉ S の (B_1°) の最小を T_2 の置き方で"""
import os
HERE=os.path.dirname(os.path.abspath(__file__)); best={}; q={}; n=set(); full=set()
for line in open(os.path.join(HERE,"ledger.tsv")):
    lo,a,b,c,w=line.rstrip("\n").split(";"); lo=int(lo); c=list(map(int,c.split(",")))
    T=set(map(int,a.split(","))) if a else set(); T2=set(map(int,b.split(","))) if b else set()
    sm=lambda i,j: sum(c[max(0,i-lo):max(0,j-lo+1)])
    for x in T:
        if x+1 in T and x-1 not in T:
            Q=tuple(t-x for t in sorted(T2) if x-6<=t<=x-1)
            if x-4 in T and x-2 not in T and x-3 not in T:
                n.add(w); prof=tuple(c[h-lo] for h in range(x-9,x+1)); full.add((prof,Q))
                for e in range(4,11): best[e]=min(best.get(e,(999,)),(sm(x-e,x),prof,Q,x))
            if x-4 not in T: q[Q]=min(q.get(Q,999),sm(x-5,x))
print("語",len(n),"違う並び",len(full))
for e in best: print("[x-%d,x] 最小"%e,best[e])
print("x-4∉S の (B_1°)、T_2 の置き方ごと:",sorted((v,k) for k,v in q.items())[:14])
print("[x-5,x]≤12 の並び:"); [print(sum(p[4:]),p,Q) for p,Q in sorted(full,key=lambda t:sum(t[0][4:]))[:14]]
