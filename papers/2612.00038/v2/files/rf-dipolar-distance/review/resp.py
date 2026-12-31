"""弱い RF の下での一重項収率の変化を、コヒーレンス込みの二次応答で出す（回転波近似・永年近似なし、RF の位相は平均）。
dρ/dt = −i[H+ω1 cos(ωt+φ)R, ρ] − kρ, ρ0 = P_S/Tr P_S, Φ = k∫Tr(P_S ρ)dt。二次の項は
Φ2/ω1² = −(k/4) Σ± Σ_ab W_ba X_ab /(k + iω_ab ± iω),  X=[R, G ρ0], W=[G' P_S, R], (Gρ)_ab=ρ_ab/(k+iω_ab), (G'P)_ba=P_ba/(k+iω_ab)
帯での平均は対数で閉じる。対角の P_S だけ残すと論文の n=2（|V|²ΔP²×ローレンツ）になる。
使い方: resp.py test | resp.py F T nat|lab Δ [k...]; # no-test"""
import sys, numpy as np; sys.path.insert(0,'..')
from core import *
def setup(A,T,D,B):
    H,SA,SB=pair(A,T,D,B); w,V=np.linalg.eigh(H.toarray()); N=len(w)
    PS=0.25*sp.identity(N)-sum(SA[a]@SB[a] for a in range(3)); P=V.conj().T@(PS@V); R=[V.conj().T@((SA[a]+SB[a])@V) for a in range(3)]
    return w,P,R
def lines(w,P,R,k,mode):
    """行列 L_ab = W_ba X_ab（和は RF の偏りごとに平均）"""
    om=2*np.pi*(w[:,None]-w[None,:]); q=P if mode=='full' else np.diag(np.diag(P)); tr=np.trace(P).real
    if mode=='block': q=np.where(np.abs(om)<3*k,P,0)
    r0=q/tr/(k+1j*om); pp=q/(k+1j*om.T); L=0
    for r in R: L=L+((pp@r-r@pp).T)*(r@r0-r0@r)
    return om,L/len(R)
def band_avg(om,L,k,lo,hi):
    a,b=2*np.pi*lo,2*np.pi*hi; s=0
    for sg in (1,-1):
        z=lambda x:k+1j*(om+sg*x); s=s+(L*(np.log(z(b))-np.log(z(a)))/(1j*sg)).sum()
    return -(k/4*s/(b-a)).real
def at(om,L,k,f): return -(k/4*sum((L/(k+1j*(om+s*2*np.pi*f))).sum() for s in (1,-1))).real
def direct(H,PS,R,k,f,w1,nper=400,T=16.):
    """時間発展（RK4 の代わりに区分一定の指数）。位相4つの平均（一次の項を消す）"""
    N=len(H); r0=PS/np.trace(PS).real; o=[]; dt=1/(f*nper); nt=int(T/k/dt); 
    for ph in (0,np.pi/2,np.pi,1.5*np.pi):
        Us=[]
        for n in range(nper):
            e,u=np.linalg.eigh(2*np.pi*H+w1*np.cos(2*np.pi*(n+.5)/nper+ph)*R); Us.append((u*np.exp(-1j*e*dt))@u.conj().T)
        # 1周期をまとめて: Heisenberg 側で P を積む
        rho=r0.astype(complex); acc=np.zeros((N,N),complex); U=np.eye(N,dtype=complex)
        for n in range(nper):   # ∫0^Tper e^{-kt} U†(t) P U(t) dt（台形）
            c=.5 if n==0 else 1.; acc+=c*np.exp(-k*n*dt)*(U.conj().T@PS@U)*dt; U=Us[n]@U
        acc+=.5*np.exp(-k*nper*dt)*(U.conj().T@PS@U)*dt; s=0
        for m in range(nt//nper+1): s+=np.exp(-k*m*nper*dt)*np.trace(acc@rho).real; rho=U@rho@U.conj().T
        o.append(k*s)
    return np.mean(o)
if __name__=='__main__':
    B=field(); Rr=rotation_CtoD()[0][1]
    if sys.argv[1]=='test':
        A,T=nuclei('fad',1,True),nuclei('trp',1,True); H,SA,SB=pair(A,T,DC,B); w,P,R=setup(A,T,DC,B); PS=(0.25*sp.identity(len(w))-sum(SA[a]@SB[a] for a in range(3))).toarray(); H=H.toarray(); R0=(SA[0]+SB[0]).toarray()
        for k in (1.,5.):
            om,L=lines(w,P,R[:1],k,'full'); _,Ld=lines(w,P,R[:1],k,'diag')
            for f in (10.,31.,47.3,60.):
                w1=.05*k; d=(direct(H,PS,R0,k,f,w1)-direct(H,PS,R0,k,f,0.))/w1**2; print(f'N={len(w)} k={k:.0e}/µs f={f}: 時間発展 {d:.6e}  二次応答 {at(om,L,k,f):.6e}  対角だけ {at(om,Ld,k,f):.6e}',flush=True)
        sys.exit()
    a,b,lab,d=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='lab',float(sys.argv[4]); ks=[float(x) for x in sys.argv[5:]] or [.1,1.,10.]; o={}
    for nm,rot,D in (('C',None,DC),('D',Rr,DD)):
        A,T=nuclei('fad',a,lab),nuclei('trp',b,lab,rot=rot); e=max(span(A,B),span(T,B)); w,P,R=setup(A,T,D,B)
        for k in ks:
            for md in ('diag','full'):
                om,L=lines(w,P,R[:2],k,md); o[nm,k,md]=(band_avg(om,L,k,e+d,e+d+10),band_avg(om,L,k,20,e-10)); del om,L
    print(f'FAD{a}·Trp{b} {sys.argv[3]} N={len(w)} 端 {e:.1f} Δ={d:.0f} （k は 1/µs。窓・内側は 1 MHz あたりの平均の収率変化/ω1²）')
    for k in ks:
        for md in ('diag','full'):
            c,x=o['C',k,md],o['D',k,md]; print(f' k={k:g} {"n=2（対角）" if md=="diag" else "コヒーレンス込"}: C 窓 {c[0]:.3e} 内 {c[1]:.3e} 窓/内 {c[0]/c[1]:.5f} | D {x[0]:.3e} {x[1]:.3e} {x[0]/x[1]:.5f} | C/D 窓 {c[0]/x[0]:.2f} 内側で割る {c[0]/c[1]/(x[0]/x[1]):.2f}',flush=True)
