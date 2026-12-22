# 予想51の等号成立: k ≤ 6 の全ラベル付き 2連結グラフと全 S を総当たり。ハミルトン閉路の有無と ChatGPT の2条件を照合
import itertools, sys
def T(g): return g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
def run(k):
    V=range(k); pairs=list(itertools.combinations(V,2)); full=(1<<k)-1
    stats={}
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
        cs=[W for W in range(1,full+1) if conn(W)]
        # ハミルトン閉路を全部
        hams=[]
        for perm in itertools.permutations(range(1,k)):
            c=(0,)+perm
            if perm[0]<perm[-1] and all(adj[c[i]]>>c[(i+1)%k]&1 for i in range(k)): hams.append(c)
        for S in range(1,full+1):
            l=bin(S).count('1')
            N=sum(1 for W in cs if W&S==S)
            lb=1+mu(l,k-l)
            assert N>=lb
            eq=(N==lb)
            if hams:
                # 条件を各ハミルトン閉路で判定（どの閉路でも同じ答えのはず）
                res=set()
                for c in hams:
                    pos={v:i for i,v in enumerate(c)}
                    marks=[i for i in range(k) if S>>c[i]&1]
                    gaps=[(marks[(j+1)%l]-marks[j]-1)%k if l>1 else k-1 for j in range(l)]
                    c1=max(gaps)-min(gaps)<=1
                    c2=True
                    for a,b in pairs:
                        if adj[a]>>b&1:
                            i,j=sorted((pos[a],pos[b]))
                            if j-i in (1,k-1): continue
                            in1=all(S>>c[t]&1 for t in range(i+1,j))
                            in2=all(S>>c[t%k]&1 for t in range(j+1,i+k))
                            if not(in1 or in2): c2=False
                    res.add(c1 and c2)
                assert res=={eq},(bits,S,res,eq)
                key=('ham',eq)
            else: key=('nonham',eq)
            stats[key]=stats.get(key,0)+1
            if key==('nonham',True) and stats[key]<=3:
                print(' 非ハミルトンで等号:',k,[p for i,p in enumerate(pairs) if bits>>i&1],[v for v in V if S>>v&1])
    print(k,stats)
for k in range(3,int(sys.argv[1])+1): run(k)
