"""K = 4 の基本の重みの表: 作る（build）と、全部の整数 b ≥ K で行 ≥ 1 を確かめる（check）。
記号と証明は Section 4⁗ of the paper。表は整数 m_k(q)（重みは W_k(q) = m_k(q)/D_W、D_W = 2^30）で v18_k_table_K4.txt に置く。

  build HEAD.npz : 線形計画の頭（浮動小数）を 1/D_W の倍数に切り上げ、b = K, K+1, … の順に
                   m_k(b) = max(頭, D_W − ⌊Alow_k(b)/S_U⌋) で継ぎ足す（Phal の規則の K 版）。探索の道具で、証明には使わない。
  check          : 表だけを読み、整数と区間演算で次を確かめる（証明に使うのはこちら）。
     (T1) 行の下界 Alow_k(b) ≥ D_W·S_U を、各段 k の K ≤ b ≤ B_k の全部で（差分のふるい、各項を切り捨て）
     (T2) Λ_k − 1 ≥ V_k/B_k（V_k は Section 4⁗ of the paper 補題 K.4 の定数。b > B_k の行は Λ_k − V_k/b ≥ 1）
     (T3) クッション (R2): K ≤ q < 4K で m_4(q) ≥ ĉ₄D_W、行 ≥ 1 + ĉ₄
     (T4) 鎖の条件: ĉ₄ ≥ κ_K·ε_K、V_4/(K·ε_K) ≤ 2.42723·10^8
     (T5) 定数 C_K の下界
行の下界: 行_k(b)·D_W·S_U ≥ Alow_k(b) := Σ_{b′≤b} Σ_{u | b′} ⌊S_U·D_{min(k,β(u))}(b′/u)/u⌋、D_j(q) = m_j(q) − m_j(q−1)。
"""
import sys, math, time, numpy as np
from fractions import Fraction as Fr
K=4; LOGD=30; D_W=1<<LOGD; S_U=1<<28; ONE=D_W*S_U
PR=[2,3,5,7]; NL=5; top=4; PER=210
import os
C4=Fr(os.environ.get('KT_C4','5/256'))
TABLE=os.environ.get('KT_TABLE','v18_k_table_K4.txt')
PROBE=[int(x) for x in os.environ.get('KT_PROBE','').split(',') if x]   # 突き合わせ用: この b での Alow/(D_W·S_U) を全段ぶん出す
def beta1(u):
    for i,p in enumerate(PR):
        if u%p==0: return i
    return top
BRES=np.array([beta1(r) if r else 0 for r in range(PER)],dtype=np.int64)  # r = 0 は 210 の倍数で段 0

def sieve(D, qs, levels, M0, M1):
    """D[j][q]（int64、q ≤ len−1）、qs = D がどれかの段で 0 でない q の配列。
    戻り値 delta[k][b−M0] = Σ_{u | b} ⌊S_U·D_{min(k,β(u))}(b/u)/u⌋（M0 ≤ b < M1）。"""
    out={k:np.zeros(M1-M0,dtype=np.int64) for k in levels}
    for q in qs:
        q=int(q); u0=-(-M0//q); u1=(M1-1)//q
        if u1<u0: continue
        us=np.arange(u0,u1+1,dtype=np.int64); idx=us*q-M0; bu=BRES[us%PER]
        col=D[:,q]*S_U
        for k in levels:
            out[k][idx]+=col[np.minimum(k,bu)]//us
    return out

def load():
    rows=[l.split() for l in open(TABLE) if l.strip() and not l.startswith('#')]
    Q=max(int(r[1]) for r in rows)
    m=np.zeros((NL,Q+2),dtype=np.int64)
    for k,q,v in rows:
        assert int(v)>0 and int(q)>=K; m[int(k),int(q)]=int(v)
    return m,Q

def build(headfile, lims):
    H=np.load(headfile)['W']; Qh=H.shape[1]+K-1
    L=max(lims); m=np.zeros((NL,L+2),dtype=np.int64); A=np.zeros(NL,dtype=np.int64)
    head=np.zeros((NL,L+2),dtype=np.int64)
    hh=np.where(H>1e-9,np.ceil(H*D_W),0).astype(np.int64); head[:,K:Qh+1]=hh
    c4=int(C4*D_W); head[top,K:4*K]=np.maximum(head[top,K:4*K],c4)
    M=K
    while M<=L:
        hi=min(2*M,L+1)
        D=np.zeros((NL,M+1),dtype=np.int64); D[:,1:M+1]=m[:,1:M+1]-m[:,0:M]
        qs=np.nonzero(np.abs(D).sum(0))[0]; qs=qs[qs>=K]
        # u ≥ 2 の分（q < M なので b = qu ≥ M なら u ≥ 2 … q = M は u = 1 で、まだ決まっていない）
        qs=qs[qs<M]
        dl=sieve(D,qs,range(NL),M,hi)
        # D[:,M] = −m[:,M−1] は u ≥ 2, b = M·u ≥ 2M で次のブロックから。u = 1 の分はここで足す
        for k in range(NL):
            # 順に: 行(b) = Aprev + Σ_{b′ ≤ b}(dl + 自分の差分)。自分の重み m_k(b) を入れると Σ 自分の差分 = m_k(b)·S_U − m_k(M−1)·S_U
            base=A[k]+np.cumsum(dl[k])-m[k,M-1]*S_U        # u ≥ 2 の分だけの下界（u = 1 の m_k(M−1) を抜いた）
            bb=np.arange(M,hi)
            need=np.maximum(0,-((base-ONE)//S_U))            # ⌈(ONE − base)/S_U⌉
            need[bb>lims[k]]=0
            w=np.maximum(need,head[k,M:hi]); m[k,M:hi]=w
            A[k]=base[-1]+w[-1]*S_U
        print(f"build: b < {hi}  top nonzero so far {int(np.count_nonzero(m[top]))}",flush=True)
        M=hi
    with open(TABLE,'w') as f:
        f.write(f"# K = {K}; W_k(q) = m/2^{LOGD}; lines: level q m. Built by v18_k_table.py build from {headfile.split('/')[-1]}, lims {lims}\n")
        for k in range(NL):
            for q in np.nonzero(m[k])[0]: f.write(f"{k} {q} {m[k,q]}\n")
    print("wrote",TABLE,"nonzeros per level",[int(np.count_nonzero(m[k])) for k in range(NL)],"last",[int(np.nonzero(m[k])[0].max()) for k in range(NL)])

def osc(k,j):
    """S = {u : min(k,β(u)) = j} の数え上げの偏差 r(y) = #{u ≤ y, u ∈ S} − αy の sup − inf（厳密、有理数）と密度 α"""
    ins=[(min(k,beta1(u))==j) for u in range(1,PER+1)]
    al=Fr(sum(ins),PER); N=0; sup=Fr(0); inf=Fr(0)
    for n in range(1,PER+1):
        inf=min(inf,N-al*n)        # y → n の左
        N+=ins[n-1]; sup=max(sup,N-al*n)
    assert N-al*PER==0
    return sup-inf, al

def fr(x):
    """mpf（2 進の有理数）を Fraction に厳密に移す"""
    sg,man,ex,_=x._mpi_[0]; v=Fr(int(man))*Fr(2)**int(ex); return -v if sg else v

def check():
    from mpmath import iv, mpf
    iv.prec=120
    t0=time.time(); m,Q=load()
    print(f"table: K={K}, D_W=2^{LOGD}, support ≤ {Q}, nonzeros {[int(np.count_nonzero(m[k])) for k in range(NL)]}, last {[int(np.nonzero(m[k])[0].max()) for k in range(NL)]}")
    D=np.zeros((NL,Q+2),dtype=np.int64); D[:,1:]=m[:,1:]-m[:,:-1]
    assert m[:,Q+1].sum()==0 and m[:,:K].sum()==0 and (m>=0).all()
    qs=np.nonzero(np.abs(D).sum(0))[0]
    # Λ_k と A′(0)、ε₀ を区間で
    Hs=[];Hp=[]
    for j in range(NL):
        h=iv.mpf(0); hp=iv.mpf(0)
        for q in np.nonzero(m[j])[0]:
            q=int(q); w=iv.mpf(int(m[j,q]))/D_W
            h+=w*iv.log(iv.mpf(q+1)/q); hp-=w*(iv.log(iv.mpf(q+1)/K)**2-iv.log(iv.mpf(q)/K)**2)/2
        Hs.append(h);Hp.append(hp)
    def dens(k):
        al=[];rem=Fr(1)
        for j in range(k): al.append(rem/PR[j]); rem*=1-Fr(1,PR[j])
        al.append(rem); return al
    Lam=[sum(iv.mpf(a.numerator)/a.denominator*Hs[j] for j,a in enumerate(dens(k))) for k in range(NL)]
    V=[]
    for k in range(NL):
        v=Fr(0)
        for j in range(k+1):
            o,al=osc(k,j); assert al==dens(k)[j]
            tvq=sum(int(q)*abs(int(D[j,q])) for q in np.nonzero(D[j])[0])
            v+=o*Fr(tvq,D_W)
        V.append(v)
    ok=True; Bk=[]
    for k in range(NL):
        lo=fr(Lam[k].a)-1      # Λ_k − 1 の下界
        assert lo>0, f"Λ_{k} ≤ 1"
        B=int(V[k]/lo)+1; Bk.append(B)
        print(f"level {k}: Λ_k − 1 ∈ [{float(Lam[k].a-1):.10e}, {float(Lam[k].b-1):.10e}]  V_k = {float(V[k]):.3f}  B_k = {B}  osc = {[str(osc(k,j)[0]) for j in range(k+1)]}")
    # (T3)
    rowsmall={}
    for b in range(K,4*K):
        r=Fr(0)
        for u in range(1,b//K+1): r+=Fr(int(m[min(top,beta1(u)),b//u]),D_W*u)
        rowsmall[b]=r; c3=(m[top,b]>=C4*D_W) and (r>=1+C4); ok&=bool(c3)
    print(f"(T3) cushion ĉ₄ = {C4}: rows K ≤ q < 4K at top level:",[f"{float(rowsmall[b]):.6f}" for b in range(K,4*K)],"OK" if ok else "FAIL")
    # (T4)
    e_lo=fr(Lam[top].a)-1; e_hi=fr(Lam[top].b)-1
    KAPPA=Fr(39189,10**7)/Fr(108893450058169,10**18)   # Σδ′ < 0.0039189 を ε₀ ≥ 0.000108893450058169 で割った（v16 補題 Z.6、命題 4′.4(i)）
    TAILC=Fr(26431)/Fr(108893450246218,10**18)          # (4‴.24) の右辺の定数を ε₀ ≤ 0.000108893450246218 で割った
    c4a=C4>=KAPPA*e_hi; c4b=V[top]/(K*e_lo)<=TAILC; ok&=c4a and c4b
    print(f"(T4) ε_K ∈ [{float(e_lo):.12e}, {float(e_hi):.12e}]  κ_K·ε_K ≤ {float(KAPPA*e_hi):.6f} ≤ ĉ₄ = {float(C4):.6f}: {c4a};  V_4/(K·ε_K) ≤ {math.ceil(V[top]/(K*e_lo)/10**2)*100:,} ≤ {float(TAILC):.5e}: {c4b}")
    # (T5)
    Ap=iv.mpf(0)
    for i in range(NL):
        val=Fr(1); der=iv.mpf(0)
        for l in range(min(i,4)):
            p=PR[l]; val*=1-Fr(1,p); der+=iv.log(p)/(p-1)
        if i<4: p=PR[i]; val/=p; der-=iv.log(p)
        d0=iv.mpf(val.numerator)/val.denominator
        Ap+=d0*der*Hs[i]+d0*Hp[i]
    gam=iv.mpf('0.5772156649015328606')+iv.mpf([-1e-19,1e-19])
    HBAR=iv.mpf('28.01122')+iv.mpf('0.00017')-gam      # Σ q_ℓ h(P_ℓ) の上界: v15/eta2.out の Σ q_ℓ r_ℓ = 28.0112169206、Σ q_ℓ|θ_ℓ| ≤ 0.000162426 を上に丸めた
    eps=Lam[top]-1
    cp=gam+Ap+eps*iv.log(2)-eps*HBAR-iv.log(iv.mpf(6)/5)/30-iv.mpf(79)/4620*iv.log(iv.mpf(12)/11)
    print(f"(T5) A_K′(0) ∈ [{math.floor(fr(Ap.a)*10**12)/10**12:.12f}, {math.ceil(fr(Ap.b)*10**12)/10**12:.12f}]  γ + A_K′(0) ≥ {math.floor(fr((gam+Ap).a)*10**10)/10**10:.10f}  C_K ≥ {math.floor(fr(cp.a)*10**11)/10**11:.11f}（下端を切り捨て）")
    if not fr(cp.a) > Fr('0.0470262'): ok=False; print("  FAIL (T5) C_K の下界が 0.0470262 以下")
    # (T1)
    lowB=max(Bk[:top]); big=Bk[top]
    assert big==max(Bk)          # ふるいは big まで回す。下の段の範囲がそれを越えないこと
    assert int(m.max())<=1<<31   # |S_U·D| ≤ 2^59。b ごとの増分は 2^59·σ(b)/b < 2^62、累積は検査のたびに下で上界を見る
    print(f"(T1) sieve: levels 0–3 up to {lowB}, top level up to {big}",flush=True)
    A={k:0 for k in range(NL)}; mins={k:None for k in range(NL)}; BLK=1<<23; M0=1
    while M0<=big:
        M1=min(M0+BLK,big+1)
        levels=[k for k in range(NL) if M0<=Bk[k]]
        dl=sieve(D,qs,levels,M0,M1)
        for k in levels:
            a=A[k]+np.cumsum(dl[k]); A[k]=int(a[-1])
            assert int(a.max())<(1<<62) and int(a.min())>-(1<<62)
            for pb in PROBE:
                if M0<=pb<M1: print(f'  probe level {k} b = {pb}: Alow/ONE = {int(a[pb-M0])/ONE:.15f}')
            lo=max(M0,K); hi=min(M1,Bk[k]+1)
            if hi>lo:
                seg=a[lo-M0:hi-M0]; i=int(np.argmin(seg)); v=int(seg[i])
                if mins[k] is None or v<mins[k][0]: mins[k]=(v,lo+i)
                if v<ONE: ok=False; print(f"  FAIL level {k} b = {lo+i}: Alow − ONE = {v-ONE}")
        if (M0//BLK)%8==0: print(f"  b < {M1}  ({time.time()-t0:.0f}s)",flush=True)
        M0=M1
    for k in range(NL): print(f"  level {k}: min over K ≤ b ≤ {Bk[k]} of (Alow − D_W·S_U)/(D_W·S_U) = {(mins[k][0]-ONE)/ONE:.3e} at b = {mins[k][1]}")
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED", f"({time.time()-t0:.0f}s)")

if __name__=="__main__":
    if sys.argv[1]=="build":
        lims=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [16000,16000,16000,16000,1<<22]
        build(sys.argv[2],lims)
    else: check()
