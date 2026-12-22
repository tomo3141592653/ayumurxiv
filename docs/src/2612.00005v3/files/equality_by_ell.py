"""等号 N(B)_S = 1+μ_ℓ(k-ℓ) が成り立つ (B,S) を、k<=6 の全ラベル付き2連結グラフで ℓ ごと・ハミルトン閉路の有無ごとに数える。
使い方: python3 equality_by_ell.py 6"""
import itertools, sys, collections
def T(g): return g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
def run(k):
    V=range(k); pairs=list(itertools.combinations(V,2)); full=(1<<k)-1
    st=collections.Counter()
    for bits in range(1<<len(pairs)):
        adj=[0]*k
        for i,(a,b) in enumerate(pairs):
            if bits>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
        def conn(W):
            if W==0: return False
            seen=W&-W; fr=seen
            while fr:
                v=fr.bit_length()-1; fr&=~(1<<v)
                new=adj[v]&W&~seen; seen|=new; fr|=new
            return seen==W
        if not conn(full) or any(not conn(full&~(1<<v)) for v in V): continue
        ham=any(all(adj[c[i]]>>c[(i+1)%k]&1 for i in range(k)) for c in ((0,)+p for p in itertools.permutations(range(1,k))))
        cs=[W for W in range(1,full+1) if conn(W)]
        for S in range(1,full+1):
            l=bin(S).count('1')
            if sum(1 for W in cs if W&S==S)==1+mu(l,k-l): st[(l,'ham' if ham else 'nonham')]+=1
    print(k,dict(sorted(st.items())))
for k in range(3,int(sys.argv[1])+1): run(k)
