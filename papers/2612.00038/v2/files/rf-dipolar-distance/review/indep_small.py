"""core.py・pt2.py を使わない、素の numpy だけの突き合わせ。FAD2·Trp2。
(1) 全対角化の S (2) V の一次の固有状態を直接作った S（論文の式を使わない） (3) 論文の式 (4) core/pt2 の値
# no-test: 点検用の計算"""
import sys, json, itertools, numpy as np
np.set_printoptions(precision=4, suppress=True); GE=28.025
def spin(I):
    d=int(2*I+1); m=I-np.arange(d); Sp=np.zeros((d,d),complex)
    for i in range(d-1): Sp[i,i+1]=np.sqrt(I*(I+1)-m[i+1]*(m[i+1]+1))
    return [(Sp+Sp.conj().T)/2,(Sp-Sp.conj().T)/2j,np.diag(m).astype(complex)]
def kron(*a):
    r=np.eye(1)
    for x in a: r=np.kron(r,x)
    return r
def rad(nuc,B):
    dims=[2]+[int(2*I+1) for _,I in nuc]; one=lambda:[np.eye(d) for d in dims]
    def op(k,M): o=one(); o[k]=M; return kron(*o)
    S=[op(0,s) for s in spin(.5)]; H=sum(B[a]*S[a] for a in range(3))
    for k,(T,I) in enumerate(nuc):
        J=[op(k+1,j) for j in spin(I)]
        H=H+sum(T[a,b]*S[a]@J[b] for a in range(3) for b in range(3))
    return H,S
def load(w,names,lab):
    d=json.load(open(f'../leb23_{w}.json'))['data']; o=[]
    for n in names:
        T=np.array(d[n]['hfc'])*GE; N=d[n]['element']=='14N'
        if lab: T,I=(T*-1.40275,.5) if N else (T*.15351,1.)
        else: I=1. if N else .5
        o.append((T,I))
    return o
DC=np.array([[1.090,-12.121,4.905],[-12.121,-7.802,7.024],[4.905,7.024,6.712]])
B=np.array([0,0,.05*GE]); sys.path.insert(0,'..')
import core, pt2
for lab,(lo,hi) in ((True,(75,85)),(False,(87,97))):
    fn,tn=core.order('fad')[:2],core.order('trp')[:2]; HA,SA=rad(load('fad',fn,lab),B); HB,SB=rad(load('trp',tn,lab),B); nA,nB=len(HA),len(HB); N=nA*nB
    span=[np.ptp(np.linalg.eigvalsh(h)) for h in (HA,HB)]; IA,IB=np.eye(nA),np.eye(nB)
    H0=np.kron(HA,IB)+np.kron(IA,HB); V=sum(DC[a,b]*np.kron(SA[a],SB[b]) for a in range(3) for b in range(3)); R=[np.kron(SA[p],IB)+np.kron(IA,SB[p]) for p in range(3)]
    if not lab: lo,hi=max(span)+12,max(span)+22
    def exact(s):
        w,U=np.linalg.eigh(H0+s*V); f=w[None,:]-w[:,None]; m=(f>lo)&(f<=hi); return sum((np.abs(U.conj().T@r@U)**2)[m].sum() for r in R)/N
    # (2) 直積の固有状態。縮退した組は 1/ΔE から除く（縮退内の回転は総和を変えない）
    ea,ua=np.linalg.eigh(HA); eb,ub=np.linalg.eigh(HB); E=(ea[:,None]+eb[None,:]).ravel(); U=np.kron(ua,ub); W=U.conj().T@V@U; dE=E[None,:]-E[:,None]
    with np.errstate(all='ignore'): X=np.where(np.abs(dE)>1e-9,W/dE,0)      # |i>1 = Σ_c |c> W_ci/(E_i−E_c)
    f=E[None,:]-E[:,None]; m=(f>lo)&(f<=hi); s2=s0=0
    for r in R: r0=U.conj().T@r@U; s0+=(np.abs(r0)**2)[m].sum(); s2+=(np.abs(r0@X+X.conj().T@r0)**2)[m].sum()
    s2/=N; pt=pt2.strength(pt2.Q(core.nuclei('fad',2,lab),core.nuclei('trp',2,lab),B,lo,hi)[0],DC); ce=core.band(*core.spectrum(core.nuclei('fad',2,lab),core.nuclei('trp',2,lab),DC,B),lo,hi)
    print('標識' if lab else '天然',fn,tn,'N',N,'幅',np.round(span,2),'帯 %.2f–%.2f'%(lo,hi)); print('  D=0 の強さ %.1e  一次の状態から %.8e  pt2 %.8e | exact 自作 %.8e core %.8e | exact/PT %.4f'%(s0,s2,pt,exact(1),ce,exact(1)/s2))
    print('  D×s の exact/(s²PT):',{s:round(exact(s)/s/s/s2,4) for s in (.01,.03,.1,.25,.5,1)})
