"""2 次元の Hall: 下りを (高さ h, その時刻までの最高到達点 H) のマスに分け、
Type I（高さ p）は h ∈ [p−5, p−1] かつ H ∈ [p+L1, p+1]、Type II は h = p+1 かつ H ∈ [p+L2, p+1] のマスから 2 単位を取る。
最大流で足りない量を語ごとに出し、最大を報告する。 python3 hall2d.py L1 L2 ファイル ..."""
import sys, networkx as nx
L1=int(sys.argv[1]); L2=int(sys.argv[2]); files=sys.argv[3:]; sys.argv=['x']
from prof import prof
worst=(-1,None); seen=set(); nw=0
for f in files:
  for w in open(f).read().split():
    if set(w)-set('+-') or w in seen or len(w)>1200: continue
    seen.add(w); u,cnt,W,tab=prof(w); n=len(w)
    cell={}; snd=[]; H=0
    for d in range(n):
        H=max(H,u[d])
        if w[d]!='-': continue
        if cnt[d]==2:
            p=u[d]; t1=d+1<n and w[d+1]=='+'
            snd.append([(h,K) for h in (range(p-5,p) if t1 else [p+1]) for K in range(p+(L1 if t1 else L2),p+2)])
        else:
            cell[(u[d],H)]=cell.get((u[d],H),0)+(4 if cnt[d]==0 else 1)
    if not snd: continue
    nw+=1
    G=nx.DiGraph()
    for i,cs in enumerate(snd):
        G.add_edge('S',('s',i),capacity=2)
        for c in cs:
            if c in cell: G.add_edge(('s',i),('c',c))
    for c,v in cell.items(): G.add_edge(('c',c),'T',capacity=v)
    if 'T' not in G: short=2*len(snd)
    else: short=2*len(snd)-nx.maximum_flow_value(G,'S','T')
    if short>worst[0]: worst=(short,(f,len(w),w if len(w)<=80 else w[:80]+'…'))
print('L1',L1,'L2',L2,'語',nw,'最大の不足',worst)
