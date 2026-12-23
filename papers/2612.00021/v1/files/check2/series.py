# exact series of D for a small box, compare z^{2d+2}, z^{2d+3} with transfer prediction
import numpy as np,itertools
def test(N,d,Ly,Lh,seed):
    rng=np.random.default_rng(seed)
    V=[(x,y,h) for x in range(d+1) for y in range(Ly) for h in range(Lh)];id={v:k for k,v in enumerate(V)}
    E=[];
    for v in V:
        for ax in range(3):
            u=list(v);u[ax]+=1;u=tuple(u)
            if u in id:E.append((v,u,ax))
    par={V[0]:None};tree=set();order=[V[0]]
    for v in order:
        for k,(a,b,_) in enumerate(E):
            for s,t in((a,b),(b,a)):
                if s==v and t not in par:par[t]=(v,k);tree.add(k);order.append(t)
    ch=[k for k in range(len(E)) if k not in tree];nc=len(ch)
    B=np.zeros((nc,len(E)),dtype=np.int64)
    def path(v):
        r=np.zeros(len(E),int)
        while par[v]:
            u,k=par[v];r[k]+=1 if E[k][0]==u else -1;v=u
        return r
    for c,k in enumerate(ch):
        a,b,_=E[k];B[c]=path(a)-path(b);B[c,k]+=1
    y0=0;hm=Lh//2-1
    hc=[k for k,(a,b,ax) in enumerate(E) if ax==2 and a[2]==hm]
    ei=E.index(((0,y0,hm),(0,y0,hm+1),2));ej=E.index(((d,y0,hm),(d,y0,hm+1),2))
    q=np.zeros(len(E),int)
    for k in hc:q[k]=rng.integers(0,2)
    q[ei]=q[ej]=0
    M=len(E);tot=N**nc
    pol={k:np.zeros(M+1,complex) for k in((0,0),(0,1),(1,0),(1,1))}
    w=np.exp(2j*np.pi/N)
    for s in range(0,tot,200000):
        n=np.arange(s,min(tot,s+200000));c=np.stack([(n//N**i)%N for i in range(nc)],1)
        J=(c@B)%N;ok=((J<=1)|(J==N-1)).all(1);J=J[ok]   # w2=0
        e=(J>0).sum(1);p=J@q
        for (a,b) in pol:
            ph=w**((p+a*J[:,ei]+b*J[:,ej])%N)
            pol[a,b]+=np.bincount(e,ph.real,M+1)+1j*np.bincount(e,ph.imag,M+1)
    K=2*d+4
    mul=lambda a,b:np.convolve(a,b)[:K]
    num=mul(pol[1,1],pol[0,0])-mul(pol[1,0],pol[0,1]);den=mul(pol[1,0],pol[0,1])
    D=np.zeros(K,complex)
    for k in range(K):D[k]=(num[k]-sum(D[i]*den[k-i] for i in range(k)))/den[0]
    # prediction
    P=[(y,h) for y in range(Ly) for h in range(Lh)];st=[(p,r) for p in P for r in P if p!=r];si={s:k for k,s in enumerate(st)}
    def G(x,end=False):
        g=np.zeros((len(st),)*2,complex)
        for (p,r) in st:
            for (y,h) in P:
                if abs(y-p[0])+abs(h-p[1])==1:
                    def phase(a,b,f):
                        if a[1]==b[1]:return 1
                        lo=min(a[1],b[1]);k=E.index(((x,a[0],lo),(x,a[0],lo+1),2));return w**(q[k]*f*(1 if b[1]>a[1] else -1))
                    if (y,h)!=r:g[si[((y,h),r)],si[(p,r)]]+=phase(p,(y,h),1)
                    elif N==3 and not end:g[si[(r,p)],si[(p,r)]]+=phase(p,r,-1)
                if abs(y-r[0])+abs(h-r[1])==1 and (y,h)!=p:
                    def ph2(a,b):
                        if a[1]==b[1]:return 1
                        lo=min(a[1],b[1]);k=E.index(((x,a[0],lo),(x,a[0],lo+1),2));return w**(-q[k]*(1 if b[1]>a[1] else -1))
                    g[si[(p,(y,h))],si[(p,r)]]+=ph2(r,(y,h))
        return g
    v=np.zeros(len(st),complex);u=(y0,hm+1);l=(y0,hm);v[si[(u,l)]]=w-1;v[si[(l,u)]]=w.conjugate()-1
    c0=np.vdot(v,v);mid=sum(np.vdot(v,G(x)@v) for x in range(1,d));ends=np.vdot(v,G(0,True)@v)+np.vdot(v,G(d,True)@v)
    print("N",N,"d",d,Ly,Lh,"lower",abs(D[:2*d+2]).max().round(9),"| z^%d"%(2*d+2),D[2*d+2].round(6),c0.round(6),"| next",D[2*d+3].round(6),"pred",(mid+ends).round(6))
for s in range(3):
    test(3,2,2,2,s);test(4,2,2,2,s);test(5,2,2,2,s);test(3,3,2,2,s)
