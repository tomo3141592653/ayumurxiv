"""1×L の帯（上下1層ずつ、自由境界）を、帯に沿った N^2 次元の転送行列で。全領域の W を一度に出す。charge_ssa.py とは別の計算順。"""
import sys,numpy as np
from charge_ssa import hat,worst
def strip(N,L,b,r,q,q2=None):
    h=hat(N,{1:b});c=hat(N,{1:b*r});k=np.arange(N);d=(k[:,None]-k[None])%N
    site=np.outer(h**3,h**3);end=np.outer(h,h);C=[site*c[(d+q*s)%N] for s in(0,1)]
    V=np.stack([(end*C[s]) for s in(0,1)]);H=h[d]
    for i in range(1,L):
        U=H@V@H;V=np.stack([U*C[s] for s in(0,1)],1).reshape(-1,N,N);V/=V.max()
    return np.log((V*end).sum((1,2))).reshape((2,)*L)
if __name__=="__main__":
    M=int(sys.argv[1]);Ns=list(map(int,sys.argv[2].split(',')))
    for N in Ns:
        for r in(1.,.5,.2,.05,.01,.001):
            out=[]
            for q in sorted({1,N//2}):
                m=min((worst(strip(N,L,b,r,q))+(L,b) for L in range(3,M+1) for b in(.5,1,1.5,2,2.5,3,4,5,7,10,14)),key=lambda x:x[0]);out.append(f"q={q}: {m[0]:.2e} {m[1]} {m[2]} L={m[3]} β={m[4]}")
            print(f"Z{N} r={r} | "+" | ".join(out),flush=True)
