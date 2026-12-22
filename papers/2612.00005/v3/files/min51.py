"""予想51（arXiv:2612.00029）を極小2連結グラフだけで全部確かめる。
根拠: (1) 辺の単調性 N(B)_S >= N(B-e)_S（B-e が2連結のとき）で、極小2連結グラフで示せば足りる。
(2) 極小2連結グラフ G の2連結な部分グラフ H は極小2連結（H-e が2連結なら、H から G へ足す耳を同じに足した G-e も2連結）。
    よって G の耳分解の途中は全部極小で、「極小のまま耳（内点>=1）を足す」生成で位数<=K の極小2連結グラフが漏れなく出る。
使い方: python3 min51.py K   （位数3〜K の全ての極小2連結グラフで、全ての S（2<=|S|<=位数/2）を確かめる）"""
import sys, itertools, time, collections
import numpy as np, networkx as nx
K=int(sys.argv[1])
T=lambda g:g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
def canon_add(bucket,G):
    h=nx.weisfeiler_lehman_graph_hash(G,iterations=3); L=bucket.setdefault((G.number_of_nodes(),h),[])
    for H in L:
        if nx.is_isomorphic(G,H): return False
    L.append(G); return True
def minimal(G): return all(not nx.is_biconnected(nx.restricted_view(G,[],[e])) for e in G.edges())
TAB={}
def tabs(n):
    if n not in TAB:
        M=1<<n; allm=np.arange(M,dtype=np.int64)
        TAB[n]=(M,allm,np.array([bin(i).count("1") for i in range(M)]),allm&(-allm))
    return TAB[n]
def F_of(G):
    n=G.number_of_nodes(); M,allm,pop,low=tabs(n); adj=[0]*n
    for a,b in G.edges(): adj[a]|=1<<b; adj[b]|=1<<a
    nb=np.zeros(M,dtype=np.int64)
    for x in range(1,M): nb[x]=nb[x&(x-1)]|adj[(x&(-x)).bit_length()-1]
    reach=low.copy()
    for _ in range(n): reach=reach|(nb[reach]&allm)
    conn=(reach==allm); conn[0]=False; F=conn.astype(np.int64)
    for i in range(n):
        bit=1<<i; idx=allm[(allm&bit)==0]; F[idx]+=F[idx|bit]
    return F
cnt=collections.Counter(); viol=0; tight=collections.Counter(); worst={}
def check(G,r):
    global viol
    n=G.number_of_nodes(); M,allm,pop,low=tabs(n); F=F_of(G); cnt[n]+=1
    for l in range(2,n//2+1):
        sel=allm[pop==l]; d=int(F[sel].min())-(1+mu(l,n-l))
        if d<0: viol+=1; print("違反!",n,l,d,sorted(G.edges()),flush=True)
        if d==0: tight[(n,l)]+=1
cur=[nx.cycle_graph(n) for n in range(3,K+1)]
for G in cur: check(G,1)
r=1
while cur:
    r+=1; t0=time.time(); seen={}; nxt=[]
    for G in cur:
        n=G.number_of_nodes()
        for t in range(1,K-n+1):
            for x,y in itertools.combinations(range(n),2):
                H=G.copy(); prev=x
                for j in range(t): H.add_edge(prev,n+j); prev=n+j
                H.add_edge(prev,y)
                if minimal(H) and canon_add(seen,H): nxt.append(H)
    cur=nxt
    for G in cur: check(G,r)
    print(f"r={r}: 極小 {len(cur)} 件（位数ごと {dict(sorted(collections.Counter(G.number_of_nodes() for G in cur).items()))}）、違反 {viol}、{time.time()-t0:.0f}秒",flush=True)
print("位数ごとの極小2連結グラフ数:",dict(sorted(cnt.items())))
print("違反の合計:",viol)
print("下界に届いた（差0）グラフ数 (位数,ℓ):",dict(sorted(tight.items())))
