"""横に並んだ3マス i,c,j（A={i,c}, B={c,j}）。上下1個ずつの双対頂点、Wilson 作用、上下対称な結合。
結合: 双対ボンド i-外 = eps, c-j = eps, i-c = b, j-外 = b, 面 = pl（pl≪eps≪1 の順に小さくする）, ほか(c-外)=big。
D=log[W(ijc)W(c)/W(ic)W(cj)] を、(1)極限の式 (2)有限の結合の和（倍精度） (3)リンクでなく磁束で書いた別の和 で比べる。"""
import numpy as np, itertools
from mpmath import mp, mpf, cos, exp, log, pi, binomial
mp.dps=40
def hat(N,b):
    w=[exp(b*(cos(2*pi*f/N)-1)) for f in range(N)];h=[sum(w[f]*cos(2*pi*s*f/N) for f in range(N)) for s in range(N)];return [x/h[0] for x in h]
def limit(N,q,b):
    h=hat(N,b);a=[x*x for x in h];bb=[h[s]*h[(s+q)%N] for s in range(N)];B=[mpf(0)]*N
    for k in range(q+1):
        B[-k%N]+=binomial(q,k)
        if 2*q==N:B[k%N]+=binomial(q,k)
    aB=[sum(a[(s-k)%N]*B[k] for k in range(N)) for s in range(N)];ip=lambda x,y:sum(u*v for u,v in zip(x,y))
    return log(ip(aB,bb)**2/(ip(aB,aB)*ip(bb,bb)))
def finite(N,q,b,eps,big,pl):
    p=np.array(hat(N,pl),float);H=np.array(hat(N,b),float);e=np.array(hat(N,eps),float);g=np.array(hat(N,big),float);k=np.arange(N);d=(k[:,None]-k[None])%N
    v=e[k][:,None,None]*H[d][:,:,None]*g[k][None,:,None]*e[d][None]*H[k][None,None]     # 順 i,c,j
    def Z(i,c,j):
        u=v
        for t,x in enumerate((i,c,j)):u=np.moveaxis(np.tensordot(p[(k[:,None]-k[None]+q*x)%N],u,(1,t)),0,t)
        return (u*v).sum()
    return np.log(Z(1,1,1)*Z(0,1,0)/Z(1,1,0)/Z(0,1,1))
if __name__=="__main__":
    print("N q | 極限の D (β=0.5,1,2,4) | β=1.5: 極限 / 有限 eps=1e-3,pl=1e-6,big=400 / eps=0.02,pl=1e-4,big=60")
    for N in range(2,13):
        for q in range(1,N//2+1):
            print(N,q,"|",*["%.3e"%float(limit(N,q,mpf(b))) for b in(.5,1,2,4)],"| %.3e / %.3e / %.3e"%(limit(N,q,mpf(1.5)),finite(N,q,1.5,1e-3,400.,1e-6),finite(N,q,1.5,.02,60.,1e-4)))
