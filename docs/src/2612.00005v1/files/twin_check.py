"""双子の補題 N(B)_S = N(B−q)_{S−q}（p,q∈S は次数2で隣が同じ、ℓ>=3）を照合する。使い方: python3 twin_check.py K"""
import sys, itertools, collections
import networkx as nx
K=int(sys.argv[1])
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
ok=bad=0
def test(G):
    global ok,bad
    n=G.number_of_nodes(); FB=F_of(G)
    for p,q in itertools.permutations(G,2):
        if not (G.degree(p)==2 and G.degree(q)==2 and set(G[p])==set(G[q])): continue
        R=[v for v in G if v!=q]; idx={v:i for i,v in enumerate(R)}; FR=F_of(nx.relabel_nodes(G.subgraph(R),idx))
        for S in range(1<<n):
            if not (S>>p&1 and S>>q&1) or bin(S).count("1")<3: continue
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
