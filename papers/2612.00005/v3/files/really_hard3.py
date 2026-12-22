"""鎖を外す一歩で片づかない (B,S) を数える。外せる鎖 P（端 x,y）が一本でも
 (i) P° に S が無い、または (ii) P° に S の外の点がある、または x∈S か y∈S、なら片づく（ear_arith2.py の数の不等式、h>=2 のとき）。
 S∖P° が1点以下なら S は一つの閉路に乗る（論文の (b)）。残りを「本当に難しい」として数える。使い方: python3 really_hard.py K"""
import sys, itertools, collections
import networkx as nx
K=int(sys.argv[1])
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
stat=collections.Counter(); shown=0
def rem_chains(G):
    deg2=[v for v in G if G.degree(v)==2]; out=[]
    for comp in nx.connected_components(G.subgraph(deg2)):
        R=[v for v in G if v not in comp]
        if nx.is_biconnected(G.subgraph(R)):
            ends={u for v in comp for u in G[v] if u not in comp}
            out.append((comp,ends))
    return out
def test(G):
    global shown
    n=G.number_of_nodes()
    if all(d==2 for _,d in G.degree()): return
    rc=rem_chains(G)
    for l in range(2,(n-1)//2+1):
        for S in itertools.combinations(range(n),l):
            S=set(S); good=False
            for comp,ends in rc:
                SP=comp&S
                if not SP: good=True; break
                if len(S-comp)<=1: good=True; break
                if comp-S or ends&S: good=True; break
            twin=False
            if not good:   # 並列の鎖の補題: 同じ端の外せる鎖 P,Q で P°,Q° ⊆ S、S ⊄ P°∪Q°
                for (c1,e1),(c2,e2) in itertools.combinations(rc,2):
                    if e1==e2 and c1<=S and c2<=S and not S<=(c1|c2): twin=True; break
            stat[(n,'片づく' if good else ('並列の鎖で片づく' if twin else '残る'))]+=1
            if not good and not twin and shown<4: shown+=1; print("例",n,sorted(S),[sorted(c) for c,_ in rc],sorted(G.edges()))
cur=[nx.cycle_graph(n) for n in range(3,K+1)]
while cur:
    seen={}; nxt=[]
    for G in cur:
        n=G.number_of_nodes()
        for t in range(1,K-n+1):
            for x,y in itertools.combinations(range(n),2):
                H=G.copy(); prev=x
                for j in range(t): H.add_edge(prev,n+j); prev=n+j
                H.add_edge(prev,y)
                if minimal(H) and canon_add(seen,H): nxt.append(H)
    cur=nxt
    for G in cur: test(G)
for k,v in sorted(stat.items()): print(k,v)
