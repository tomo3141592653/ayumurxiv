# mod2 2-サイクル S ごとに B(S)=(1/2)∂S~ が S の中で境界か（Z4 が Z2xZ2 に分かれる必要十分）
import itertools,random,sys
def cx(dims,per):
    d=len(dims);idx={}
    def can(v): return tuple(x%n if p else x for x,n,p in zip(v,dims,per))
    def ok(v,ax): return all(p or v[i]+(i in ax)<=dims[i] for i,p in enumerate(per))
    V=list(itertools.product(*[range(n if p else n+1) for n,p in zip(dims,per)]))
    E={(v,a):None for v in V for a in range(d) if ok(v,(a,))}
    for k,e in enumerate(E):E[e]=k
    P=[]
    for v in V:
        for a,b in itertools.combinations(range(d),2):
            if ok(v,(a,b)):
                s=lambda v,a:can(tuple(x+(i==a) for i,x in enumerate(v)))
                bd={}
                for e,c in (((v,a),1),((s(v,a),b),1),((s(v,b),a),-1),((v,b),-1)):bd[E[e]]=bd.get(E[e],0)+c
                P.append(bd)
    return P,len(E)
def ker(P):
    piv={};K=[]
    for i,b in enumerate(P):
        r=sum(1<<e for e,c in b.items() if c%2);t=1<<i
        while r:
            h=r.bit_length()
            if h in piv: r^=piv[h][0];t^=piv[h][1]
            else: piv[h]=(r,t);break
        if not r:K.append(t)
    return K
def bad(S,P):
    B={};piv={}
    for i in S:
        for e,c in P[i].items():B[e]=B.get(e,0)+c
    r=sum(1<<e for e,c in B.items() if (c//2)%2)
    if not r:return False
    for i in S:
        x=sum(1<<e for e,c in P[i].items() if c%2)
        while x:
            h=x.bit_length()
            if h in piv:x^=piv[h]
            else:piv[h]=x;break
    while r:
        h=r.bit_length()
        if h in piv:r^=piv[h]
        else:return True
    return False
random.seed(1)
for dims,per in (((2,2,2),(0,0,0)),((3,3,3),(0,0,0)),((1,1,1,1),(0,)*4),((2,1,1,1),(0,)*4),((2,2,1,1),(0,)*4),((2,2,2,1),(0,)*4),((2,2,2),(1,1,1)),((3,3,3),(1,1,1))):
    P,ne=cx(dims,per);K=ker(P);k=len(K);n=0;b=0;mn=999
    it=range(1,1<<k) if k<=14 else (random.getrandbits(k) for _ in range(4000))
    for m in it:
        t=0
        for i in range(k):
            if m>>i&1:t^=K[i]
        S=[i for i in range(len(P)) if t>>i&1];n+=1
        if bad(S,P):b+=1;mn=min(mn,len(S))
    print(dims,"周期" if per[0] else "開","プラケット",len(P),"サイクルの次元",k,"調べた",n,"持ち上がらない",b,"最小面積",mn,flush=True)
