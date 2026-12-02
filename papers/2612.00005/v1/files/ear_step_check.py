"""論文 Lemma 52(b) の耳の一歩を照合: 外せる鎖 P（内点 t 個、S を含まない）で H=B−P° とすると
N(B)_S − N(H)_S ≥ µ_ℓ(m+t) − µ_ℓ(m)（m = |H|−ℓ）。使い方: python3 ear_step_check.py K"""
import sys, itertools, collections
import networkx as nx
K=int(sys.argv[1])
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
ok=bad=0; minslack=None
def test(G):
    global ok,bad,minslack
    n=G.number_of_nodes(); FB=F_of(G)
    deg2=[v for v in G if G.degree(v)==2]
    for comp in nx.connected_components(G.subgraph(deg2)):
        R=[v for v in G if v not in comp]
        if len(comp)==n or not nx.is_biconnected(G.subgraph(R)): continue
        idx={v:i for i,v in enumerate(R)}; FH=F_of(nx.relabel_nodes(G.subgraph(R),idx)); t=len(comp)
        for l in range(1,len(R)+1):
            for S in itertools.combinations(R,l):
                Sm=sum(1<<v for v in S); SH=sum(1<<idx[v] for v in S); m=len(R)-l
                d=int(FB[Sm])-int(FH[SH])-(mu(l,m+t)-mu(l,m))
                if d>=0: ok+=1
                else: bad+=1
                minslack=d if minslack is None else min(minslack,d)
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
print("成り立つ",ok,"破れる",bad,"最小の余裕",minslack)
