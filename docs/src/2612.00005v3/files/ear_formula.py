"""S の点を内点に持つ鎖 P を外す一歩の式を照合する。
P: x - p_1 .. p_t - y（内点は次数2）、S_P = S∩P°（s 点）が P° を隙間 g_0..g_s に分ける。H = B − P°、S_H = S∖P°（空でないとき）。
N(B)_S = γ' + (β_x−β_xy) + (β_y−β_xy) + β_xy·(Σ_{i=1}^{s−1} T(g_i) + T(g_0−1) + T(g_s−1)) + g_0·β_y + g_s·β_x、β_xy = N(H)_{S_H∪{x,y}}
（R=∅ のときだけ鎖が x と y をつなぐので γ'、R が内側なら x 側と y 側の切れ端は H の中でつながる必要があり β_xy）
γ' = N(H+xy)_{S_H∪{x,y}}、β_x = N(H)_{S_H∪{x}}、β_y = N(H)_{S_H∪{y}}。T(−1)=0。
使い方: python3 ear_formula.py K"""
import sys, itertools, collections
import networkx as nx
K=int(sys.argv[1])
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
T2=lambda g: g*(g+1)//2 if g>=0 else 0
ok=bad=0; shown=0
def Fsub(G,nodes,extra_edge=None):
    H=G.subgraph(nodes).copy()
    if extra_edge: H.add_edge(*extra_edge)
    idx={v:i for i,v in enumerate(sorted(H))}; return F_of(nx.relabel_nodes(H,idx)),idx
def test(G):
    global ok,bad,shown
    n=G.number_of_nodes()
    if all(d==2 for _,d in G.degree()): return
    FB=F_of(G)
    deg2=[v for v in G if G.degree(v)==2]
    for comp in nx.connected_components(G.subgraph(deg2)):
        R=[v for v in G if v not in comp]
        if not nx.is_biconnected(G.subgraph(R)): continue
        P=G.subgraph(comp); ends=[v for v in comp if P.degree(v)<=1]
        # 道の順に並べる
        start=ends[0]; order=[start]
        while len(order)<len(comp):
            nx_=[u for u in P[order[-1]] if u not in order]; order.append(nx_[0])
        if len(comp)==1: x,y=list(G[order[0]])
        else:
            x=[u for u in G[order[0]] if u not in comp][0]; y=[u for u in G[order[-1]] if u not in comp][0]
        Fh,ih=Fsub(G,R); Fg,ig=Fsub(G,R,(x,y))
        for Sm in range(1,1<<n):
            SP=[i for i,v in enumerate(order) if Sm>>v&1]
            SH=[v for v in R if Sm>>v&1]
            if not SP or not SH: continue
            t=len(order); s=len(SP)
            g=[SP[0]]+[SP[i+1]-SP[i]-1 for i in range(s-1)]+[t-1-SP[-1]]
            mk=lambda idx,vs: sum(1<<idx[v] for v in set(vs))
            gam=int(Fg[mk(ig,SH+[x,y])]); bx=int(Fh[mk(ih,SH+[x])]); by=int(Fh[mk(ih,SH+[y])]); bxy=int(Fh[mk(ih,SH+[x,y])])
            rhs=gam+(bx-bxy)+(by-bxy)+bxy*(sum(T2(gi) for gi in g[1:-1])+T2(g[0]-1)+T2(g[-1]-1))+g[0]*by+g[-1]*bx
            if int(FB[Sm])==rhs: ok+=1
            else:
                bad+=1
                if shown<3: shown+=1; print("不一致",int(FB[Sm]),rhs,g,x,y,order,bin(Sm),sorted(G.edges()))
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
