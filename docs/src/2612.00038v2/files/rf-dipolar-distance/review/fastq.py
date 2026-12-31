"""Q 行列を nA³+nB³ の手間で出す。分母は Ω だけで決まる（F^{pi}(Ω)=(S^p∘g1)S^i+S^i(S^p∘g2)）ので、Ω を格子で止め、
A の遷移と B の遷移のグラム行列を ω の細かい箱に入れて畳み込む。箱の幅 bw、Ω の格子 dO。
使い方: fastq.py check | fastq.py conv nat|lab Δ "F,T F,T ..." ; # no-test"""
import sys, time, numpy as np; sys.path.insert(0,'..')
from core import *; import pt2
def gram(E,S,Om,lo,bw,nb,row=256):
    """各 p について X=[F^{p0..2}, S^0..2] の Σ conj(X)X を ω の箱ごとに。形 (3,nb,6,6)"""
    n=len(E); G=np.zeros((3,nb,6,6),complex); ST=S
    d=E[:,None]-E[None,:]; g1=(1/(d-Om)).astype(np.float32); g2=(1/(Om-d)).astype(np.float32)   # g1[a',c]=1/((Ea'-Ec)-Ω), g2[c,a]=1/(Ω-(Ec-Ea))
    for p in range(3):
        R2=S[p]*g2
        for s in range(0,n,row):
            q=slice(s,min(n,s+row)); m=d[q]; k=np.floor((m-lo)/bw).astype(np.int32); ok=(k>=0)&(k<nb)
            if not ok.any(): continue
            L=S[p][q]*g1[q]; X=[(L@ST[i]+ST[i][q]@R2)[ok] for i in range(3)]+[ST[i][q][ok] for i in range(3)]; kk=k[ok]
            for u in range(6):
                for v in range(u,6):
                    z=X[u].conj()*X[v]; h=np.bincount(kk,z.real,nb)+1j*np.bincount(kk,z.imag,nb); G[p,:,u,v]+=h
                    if v>u: G[p,:,v,u]+=h.conj()
    return G
def Qfast(A,T,B,lo,hi,bw=.05,dO=2.):
    e=[]; 
    for nuc in (A,T):
        w,V=np.linalg.eigh(single(nuc,B)[0].toarray()); e.append((w,np.array([(V.conj().T@(s@V)).astype(np.complex64) for s in single(nuc,B)[1]])))
    (EA,SA),(EB,SB)=e; nuA,nuB=np.ptp(EA),np.ptp(EB); Q=np.zeros((9,9),complex); K=int(round((hi-lo)/dO))
    a0=lo-nuB-1; b0=lo-nuA-1; nbA=int((nuA-a0)/bw)+2; nbB=int((nuB-b0)/bw)+2
    for g in range(K):
        l,h=lo+g*dO,lo+(g+1)*dO; Om=(l+h)/2; GA=gram(EA,SA,Om,a0,bw,nbA); GB=gram(EB,SB,Om,b0,bw,nbB)
        # 箱の中心の和 a0+b0+(i+j+1)bw が (l,h] に入る組（端は半分ずつの重み）
        c=np.concatenate([np.zeros((3,1,6,6)),np.cumsum(GB,1)],1)          # 累積和
        cen=a0+b0+(np.arange(nbA)+1)*bw                                     # j=0 のときの和
        def cum(x): t=np.clip((x-cen)/bw+.5,0,nbB); i=np.minimum(t.astype(int),nbB-1); f=(t-i)[None,:,None,None]; return c[:,i]*(1-f)+c[:,i+1]*f
        M=cum(h)-cum(l)     # (3,nbA,6,6): A の箱ごとの相手の和
        sF,sS=slice(0,3),slice(3,6)
        for x,y,xb,yb in ((sF,sF,sS,sS),(sF,sS,sS,sF),(sS,sF,sF,sS),(sS,sS,sF,sF)):
            Q+=np.einsum('pnik,pnjl->ijkl',GA[:,:,x,y],M[:,:,xb,yb],optimize=True).reshape(9,9)
    return Q.real/(len(EA)*len(EB)),nuA,nuB,len(EA)*len(EB)
ns=np.random.default_rng(5).normal(size=(5000,3)); ns/=np.linalg.norm(ns,axis=1)[:,None]
def spread(q,r): P=KAPPA/2/r**3*(np.eye(3)[None]-3*np.einsum('ki,kj->kij',ns,ns)).reshape(-1,9); return np.einsum('ki,ij,kj->k',P,q,P)
if __name__=='__main__':
    B=field(); R=rotation_CtoD()[0][1]
    if sys.argv[1]=='check':
        for a,b,lab,d in ((3,3,False,12),(4,3,False,12),(4,4,False,12),(4,3,True,23.157)):
            A,T=nuclei('fad',a,lab),nuclei('trp',b,lab); e=max(span(A,B),span(T,B)); t=time.time(); q=pt2.Q(A,T,B,e+d,e+d+10)[0]; t1=time.time(); f=Qfast(A,T,B,e+d,e+d+10)[0]; t2=time.time()
            print(a,b,lab,'S pt2 %.5e fast %.5e 比 %.4f  Q の相対差 %.1e  秒 %.1f %.1f'%(pt2.strength(q,DC),pt2.strength(f,DC),pt2.strength(f,DC)/pt2.strength(q,DC),np.linalg.norm(f-q)/np.linalg.norm(q),t1-t,t2-t1),flush=True)
        sys.exit()
    lab=sys.argv[2]=='lab'; d=float(sys.argv[3])
    for s in sys.argv[4].split():
        a,b=map(int,s.split(',')); o=[]; t=time.time()
        for rot,D,r in ((None,DC,1.7594),(R,DD,2.1251)):
            A,T=nuclei('fad',a,lab),nuclei('trp',b,lab,rot=rot); e=max(span(A,B),span(T,B)); q,x,y,N=Qfast(A,T,B,e+d,e+d+10); v=spread(q,r); o.append((pt2.strength(q,D),v.min(),v.max(),e))
        c,x=o; print(f'{sys.argv[2]} FAD{a}·Trp{b} N={N} 端 {c[3]:.1f} Δ={d:g}: C {c[0]:.3e} D {x[0]:.3e} C/D {c[0]/x[0]:.3f}  向き max/min C {c[2]/c[1]:.2f} D {x[2]/x[1]:.2f}  C最小/D最大 {c[1]/x[2]:.2f}  {time.time()-t:.0f}s',flush=True)
