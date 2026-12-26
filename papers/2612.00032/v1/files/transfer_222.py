"""Independent check of the periodic 2x2x2 numbers: sum over LINK variables (not over plaquette chains),
organised as a transfer in the third direction.  Z = sum_{U0,U1} A(U0)A(U1) k(U0-U1)^2,
A(U) = product of the weights of the 4 spatial plaquettes of a 2x2 periodic slice (8 links),
k(D) = sum over the 4 temporal links g of prod_l w(D_l + g(x+l) - g(x))."""
import itertools,sys,numpy as np
def Zraw(N,beta):
    w=np.exp(beta*np.cos(2*np.pi*np.arange(N)/N))
    sites=[(x,y) for x in range(2) for y in range(2)];sid={s:i for i,s in enumerate(sites)}
    lid={(s,m):2*sid[s]+m for s in sites for m in range(2)}            # 8 spatial links
    sh=lambda s,m:((s[0]+(m==0))%2,(s[1]+(m==1))%2)
    U=np.array(list(itertools.product(range(N),repeat=8)))              # N^8 x 8, C order = index
    A=np.ones(len(U))
    for s in sites:
        F=(U[:,lid[s,0]]+U[:,lid[sh(s,0),1]]-U[:,lid[sh(s,1),0]]-U[:,lid[s,1]])%N
        A*=w[F]
    k=np.zeros(len(U))
    for g in itertools.product(range(N),repeat=4):
        t=np.ones(len(U))
        for s in sites:
            for m in range(2):
                t*=w[(U[:,lid[s,m]]+g[sid[sh(s,m)]]-g[sid[s]])%N]
        k+=t
    shp=(N,)*8;Af=np.fft.fftn(A.reshape(shp))
    corr=np.fft.ifftn(Af*np.conj(Af)).real                               # sum_U A(U)A(U-D)
    return float((corr.reshape(-1)*k**2).sum())
for t in (0.1,0.3,0.5,0.7,0.9):
    beta=2*np.arctanh(t);z4=Zraw(4,beta);z2=Zraw(2,beta/2)
    r=z4/z2**2;c=np.cosh(beta/2)**48*4**24                               # normalisation (2): u(0)=1
    print("t=%.1f  Z4/(Z2)^2 = %.12f   1-ratio = %.6e   [(Z2)^2-Z4]/t^12 in the normalisation of (2) = %.4f"%(t,r,1-r,(z2**2-z4)/c/t**12))
