"""Sign of the smallest values reported by long.py, in integer arithmetic. Every line of output/z6_iso_long.txt names the configuration with
the smallest D/mu_1^d for one pattern m and one beta. That configuration is recomputed here with exp(-beta/2) replaced by the nearest
fraction z with denominator at most 200. All weights are positive integers. After each column the vector is divided by a power of two and
rounded down, so that its largest entry keeps BITS bits. Rounding an entry v down changes it by a relative amount below 1/v; as all terms
of the sums are positive, the relative error of every Z is at most the sum of the largest of these amounts over the columns (err below).
The sign of D'=Z11*Z00/(Z10*Z01)-1 is certified if |D'| exceeds 8*err. With 'exact' as last argument nothing is rounded.
Usage: certify_long.py Ly [part parts] [exact]"""
import re,sys,math,numpy as np
from fractions import Fraction as F
from exact import build,hint
BITS=640
def run(N,q,Ly,cols,pi,pj,h,exact):
    n=2*Ly;ix=np.indices((N,)*n);H=np.array(h,dtype=object);one=np.ones((N,)*n,dtype=object);err=[0.]
    def cut(v):
        if exact:return v
        s=max(int(v.max()).bit_length()-BITS,0);v=v>>s;lo=int(v.min());assert lo>2**60;err[0]+=1./lo;return v
    base=one
    for y in range(Ly):
        for t in(0,1):
            base=base*H[ix[2*y+t]]**(1+(y==0)+(y==Ly-1))
            if y+1<Ly:base=base*H[(ix[2*y+t]-ix[2*y+2+t])%N]
    end=one
    for a in range(n):end=end*H[ix[a]]
    K=np.array([[h[(a-b)%N] for b in range(N)] for a in range(N)],dtype=object);C={}
    def col(m):
        if m not in C:
            x=base
            for y in range(Ly):x=x*H[(ix[2*y]-ix[2*y+1]+q*(m>>y&1))%N]
            C[m]=x if exact else cut(x)
        return C[m]
    def T(v):
        w=v.reshape(N,-1)
        for _ in range(n):w=K.dot(w).T.reshape(N,-1)
        return cut(w.reshape((N,)*n))
    X=len(cols);mid=(pi[0]+pj[0]+1)//2;assert pi[0]<mid<=pj[0]
    def half(order,p):                                                    # vectors without and with the added cell; the common columns are done once
        v=[None];
        for x in order:
            k=[cols[x]]+([cols[x]|1<<p[1]] if x==p[0] else [])
            w=[end] if v[0] is None else [T(a) for a in v]
            v=[w[0]*col(k[0]),w[0]*col(k[1])] if len(k)==2 else [a*col(k[0]) for a in w]
        return v
    L=[T(a) for a in half(range(mid),pi)];R=half(range(X-1,mid-1,-1),pj)
    Z=[[int((a*b).sum()) for b in R] for a in L];return F(Z[1][1]*Z[0][0],Z[1][0]*Z[0][1])-1,err[0]
if __name__=="__main__":
    a=sys.argv[1:];exact="exact" in a;a=[x for x in a if x!="exact"];Ly=int(a[0]);part,parts=(int(a[1]),int(a[2])) if len(a)>2 else (0,1);n=0;cnt={"+":0,"-":0,"undecided":0}
    for l in [l for l in open("output/z6_iso_long.txt") if f" Ly={Ly} " in l][part::parts]:
        pat,k,b,mu,val,d,gl,gr=re.search(r"m=(\d+) k=(\d+) .*β=([\d.]+): μ1,μ2=([\d.]+),.*min D/μ1\^d=(\S+) \(d=(\d+), left (\S+) right (\S+);",l).groups()
        d=int(d);z=F(math.exp(-float(b)/2)).limit_denominator(200);cols,pi,pj=build(Ly,int(pat,2),d+1,gl,gr,int(k))
        D,err=run(6,3,Ly,cols,pi,pj,hint(6,z),exact);x=float(D);s="undecided" if abs(x)<=8*err else "+" if x>0 else "-";cnt[s]+=1;n+=1
        print(f"width {Ly} m={pat} beta={b} z={z} columns={len(cols)}: sign {s}  D'={x:.4e} (error below {8*err:.0e})  D'/mu1^d={x/float(mu)**d:.2e} (floating point, exact beta: {val})",flush=True)
    print(f"width {Ly} part {part}/{parts}: {n} configurations, signs {cnt}")
