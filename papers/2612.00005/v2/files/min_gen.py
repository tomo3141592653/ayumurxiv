"""極小2連結グラフの数を2通りで数えて比べる。
(1) 全列挙: 閉路から耳を足して位数≤N・閉路数≤N−3 の2連結グラフを全部作り、極小のものを数える
(2) 制限つき: 途中のグラフも極小2連結のものだけを残して耳を足す
位数ごとの数が一致すれば、(2) で全部の極小2連結グラフが出ている（位数≤N で）。"""
import sys, itertools, networkx as nx, collections
N=int(sys.argv[1])
def canon_add(bucket,G):
    h=nx.weisfeiler_lehman_graph_hash(G,iterations=3); L=bucket.setdefault((G.number_of_nodes(),h),[])
    for H in L:
        if nx.is_isomorphic(G,H): return False
    L.append(G); return True
def minimal(G): return all(not nx.is_biconnected(nx.restricted_view(G,[],[e])) for e in G.edges())
def run(restrict):
    cur=[nx.cycle_graph(n) for n in range(3,N+1)]; cnt=collections.Counter(n for n in range(3,N+1))
    for r in range(2,N-2):
        seen={}; nxt=[]
        for G in cur:
            n=G.number_of_nodes()
            for t in range(0,N-n+1):
                if restrict and t==0: continue          # 弦を足すと極小でなくなる
                for x,y in itertools.combinations(range(n),2):
                    if t==0 and G.has_edge(x,y): continue
                    H=G.copy(); prev=x
                    for j in range(t): H.add_edge(prev,n+j); prev=n+j
                    H.add_edge(prev,y)
                    if restrict and not minimal(H): continue
                    if canon_add(seen,H): nxt.append(H)
        cur=nxt
        for G in cur:
            if minimal(G): cnt[G.number_of_nodes()]+=1
    return dict(sorted(cnt.items()))
a=run(False); b=run(True)
print("全列挙からの極小:",a); print("制限つき生成  :",b); print("一致" if a==b else "不一致")
