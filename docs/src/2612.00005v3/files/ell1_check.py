"""ℓ = 1 の確認（v3、補題 6.4 と定理 2 の ℓ = 1）。k<=K の全ラベル付き2連結グラフ B と頂点 v について
 (1) N(B)_{v} = 1 + T(k-1) となるのは、B が閉路か、閉路に v の両隣を結ぶ弦を1本足したものに限ること
 (2) 極小2連結で閉路でない B では N(B)_{v} >= 2 + T(k-1) であること
を総当たりで確かめる。使い方: python3 ell1_check.py 6"""
import itertools, sys
def T(g): return g*(g+1)//2
def run(k):
    V=range(k); pairs=list(itertools.combinations(V,2)); full=(1<<k)-1
    def mk(bits):
        adj=[0]*k
        for i,(a,b) in enumerate(pairs):
            if bits>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
        return adj
    def conn(adj,W):
        if W==0: return False
        seen=W&-W; fr=seen
        while fr:
            v=fr.bit_length()-1; fr&=~(1<<v)
            new=adj[v]&W&~seen; seen|=new; fr|=new
        return seen==W
    def two(adj): return conn(adj,full) and all(conn(adj,full&~(1<<v)) for v in V)
    neq=nmin=0; bad=0; minsurplus=None
    for bits in range(1<<len(pairs)):
        adj=mk(bits)
        if not two(adj): continue
        ne=bin(bits).count('1'); deg=[bin(a).count('1') for a in adj]
        iscycle=(ne==k)
        minimal=all(not two(mk(bits&~(1<<i))) for i in range(len(pairs)) if bits>>i&1)
        cs=[W for W in range(1,full+1) if conn(adj,W)]
        for v in V:
            N=sum(1 for W in cs if W>>v&1)
            eq=(N==1+T(k-1))
            # 予想される形: 閉路、または 辺数 k+1 で、v の次数2、v の両隣が隣接、B から その辺を除くと閉路
            shape=iscycle
            if not shape and ne==k+1 and deg[v]==2:
                a,b=[u for u in V if adj[v]>>u&1]
                if adj[a]>>b&1:
                    i=pairs.index((min(a,b),max(a,b)))
                    a2=mk(bits&~(1<<i))
                    shape=two(a2) and all(bin(x).count('1')==2 for x in a2)
            if eq!=shape: bad+=1
            if eq: neq+=1
            if minimal and not iscycle:
                nmin+=1; s=N-1-T(k-1)
                minsurplus=s if minsurplus is None else min(minsurplus,s)
    print(f"k={k}: 等号 {neq} 組, 形と食い違い {bad}, 極小2連結・非閉路 {nmin} 組, 最小の余り {minsurplus}")
for k in range(3,int(sys.argv[1])+1): run(k)
