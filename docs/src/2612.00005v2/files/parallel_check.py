"""並列の鎖の補題 N(B)_S = N(B−Q°)_{S∖Q°} を照合（同じ端の外せる鎖 P,Q、P°∪Q° ⊆ S、S ⊄ P°∪Q°）。使い方: python3 parallel_check.py K"""
import sys, itertools, collections
import networkx as nx
K=int(sys.argv[1])
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
ok=bad=0
def test(G):
    global ok,bad
    n=G.number_of_nodes(); FB=F_of(G)
    deg2=[v for v in G if G.degree(v)==2]; rc=[]
    for comp in nx.connected_components(G.subgraph(deg2)):
        R=[v for v in G if v not in comp]
        if nx.is_biconnected(G.subgraph(R)): rc.append((comp,frozenset(u for v in comp for u in G[v] if u not in comp)))
    for (P,e1),(Q,e2) in itertools.permutations(rc,2):
        if e1!=e2: continue
        R=[v for v in G if v not in Q]; idx={v:i for i,v in enumerate(R)}; FR=F_of(nx.relabel_nodes(G.subgraph(R),idx))
        base=sum(1<<v for v in P|Q)
        rest=[v for v in G if v not in P|Q]
        for r in range(1,len(rest)+1):
            for extra in itertools.combinations(rest,r):
                S=base|sum(1<<v for v in extra)
                SR=sum(1<<idx[v] for v in R if S>>v&1)
                if int(FB[S])==int(FR[SR]): ok+=1
                else: bad+=1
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
print("一致",ok,"不一致",bad)
