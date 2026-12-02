"""本当に難しい場合（葉が全部 S の点1つ・並列なし）をランダムに作り、最後の補題
「ある葉 x–q–y と向きで N(H−x)_{S_H∪{y}} ≥ ⌈m/ℓ⌉（H=B−q）」と予想51を確かめる。
作り方: K_4 の骨格（辺は全部仮想）を木状につなぐ。各骨格の辺は「S の点1つの葉」か「S の外の道でつないだ子の K_4」。
使い方: python3 leaf_random.py 試行数 seed"""
import sys, random, math, itertools
import networkx as nx
N_TRY=int(sys.argv[1]); random.seed(int(sys.argv[2])); LMAX=int(sys.argv[3]) if len(sys.argv)>3 else 3
T=lambda g:g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
def count_conn(G,Tset,limit=10**9):
    """Tset を含む連結集合の数。抜く点の集合 X を小さい順にたどり、limit に届いたら打ち切る"""
    rest=[v for v in G if v not in Tset]; c=0; allv=set(G)
    for r in range(len(rest)+1):
        for X in itertools.combinations(rest,r):
            W=allv-set(X)
            if nx.is_connected(G.subgraph(W)):
                c+=1
                if c>=limit: return c
    return c
def build(depth_max):
    G=nx.Graph(); cnt=[0]; S=set(); leaves=[]
    def new():
        cnt[0]+=1; return cnt[0]-1
    def rnode(x,y,depth):   # 極 x,y を持つ K_4 骨格（辺 xy は親への仮想辺）
        c,d=new(),new(); V=[x,y,c,d]
        for e in [(x,c),(x,d),(y,c),(y,d),(c,d)]:
            if depth<depth_max and random.random()<0.35: child(e[0],e[1],depth+1)
            else:
                q=new(); G.add_edge(e[0],q); G.add_edge(q,e[1]); S.add(q); leaves.append((q,e[0],e[1]))
    def child(x,y,depth):   # S ノード: x – 道 – u =K4= v – 道 – y
        u,v=new(),new()
        for (s,t) in [(x,u),(v,y)]:
            prev=s
            for _ in range(random.randint(0,LMAX)): w=new(); G.add_edge(prev,w); prev=w
            G.add_edge(prev,t)
        rnode(u,v,depth)
    a,b=new(),new(); child(a,b,0); rnode(a,b,0)  # 根: a,b を極に、両側に骨格
    return G,S,leaves
done=0; tries=0
while done<N_TRY and tries<N_TRY*50:
    tries+=1
    G,S,leaves=build(2)
    k=G.number_of_nodes(); 
    # S の外の点を少しだけ S に足してもよい（葉以外）
    extra=[v for v in G if v not in S and random.random()<0.08]
    S2=S|set(extra); l=len(S2); m=k-l
    if not (2*l<=k-1) or m>60 or not nx.is_biconnected(G): continue
    if any(nx.is_biconnected(nx.restricted_view(G,[],[e])) for e in G.edges()): continue   # 極小でない
    done+=1; need=math.ceil(m/l); best=0
    for q,x,y in leaves:
        for xx,yy in [(x,y),(y,x)]:
            H=G.copy(); H.remove_nodes_from([q,xx])
            best=max(best,count_conn(H,(S2-{q})|{yy},need))
            if best>=need: break
        if best>=need: break
    NS=count_conn(G,S2,1+mu(l,m))
    print(f"位数{k} ℓ{l} m{m}: 補題の最大値 {best}（必要 {need}）{'OK' if best>=need else '★足りない'}  N(B)_S≥{NS} 下界{1+mu(l,m)} {'OK' if NS>=1+mu(l,m) else '★違反'}",flush=True)
