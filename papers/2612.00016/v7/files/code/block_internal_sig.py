import itertools, collections
def walks(m):
    L=2*m
    for bits in itertools.product((1,-1),repeat=L):
        h=0; ok=True; hs=[0]
        for b in bits:
            h+=b; hs.append(h)
            if h<0: ok=False;break
        if ok and hs[-1]==0 and all(x>=1 for x in hs[1:-1]): yield bits,hs
for m in range(1,10):
    g=collections.defaultdict(set)
    for bits,hs in walks(m):
        # 高さは 16+hs[i]（i は 0..L-1）
        u=[16+x for x in hs[:-1]]; A=sum(x-16 for x in u)
        sig=[]
        for t,b in enumerate(bits):
            if b==1:
                q=u[t]  # up from height q
                if q in(16,17,18):
                    w=any(u[s]==q-1 and sum(u[i]-(q-1) for i in range(s,t))==-1 for s in range(t))
                    sig.append((q,w))
        g[(2*m,A)].add(tuple(sorted(collections.Counter(sig).items())))
    amb=sum(1 for k,v in g.items() if len(v)>1)
    print(m,len(g),'ambiguous (L,A):',amb, 'max sigs',max(len(v) for v in g.values()))
