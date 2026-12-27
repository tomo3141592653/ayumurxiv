"""agy の証明の恒等式を数で確かめる: 補題2(1)(2)、補題3(1)(2)、補題4、補題5(1)。"""
import itertools, numpy as np, sys
n=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2]))
exec(open('scan_W.py').read().split("def W(")[0].replace("n=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); sec=float(sys.argv[3])","sec=0"))
worst={k:0 for k in ["L2.1","L2.2","L3.1","L3.2","L4","L5.1"]}; cnt=0
while cnt<40:
    M=rand()
    if np.abs(M).max()>15 or not conn(M): continue
    cnt+=1; C=M[:,:n].astype(float); D=M[:,n:].astype(float)
    x=rng.normal(0,1.5,n); b=1+rng.exponential(.8,n); z=x+1j*b
    V=C*z+D; P=np.linalg.det(V)
    def Pz(w): return np.linalg.det(C*w+D)
    # 補題3(2)
    Dx=C*x+D; s=0
    for r in range(n+1):
        for I in itertools.combinations(range(n),r):
            for J in itertools.combinations(range(n),n-r):
                s+=np.linalg.det(np.hstack([C[:,list(I)],Dx[:,list(J)]]))**2*np.prod(b[list(I)])*np.prod([b[k] for k in range(n) if k not in J])
                Ic=[k for k in range(n) if k not in I]; Jc=[k for k in range(n) if k not in J]
                d1=abs(np.linalg.det(np.hstack([C[:,list(I)],Dx[:,list(J)]]))); d2=abs(np.linalg.det(np.hstack([C[:,Jc],Dx[:,Ic]]))); worst["L3.1"]=max(worst["L3.1"],abs(d1-d2))
    worst["L3.2"]=max(worst["L3.2"],abs(s-abs(P)**2)/abs(P)**2)
    # 補題2(1): Δ1 = Σ_j β_j |Q_{1,j}|^2
    w=z.copy(); w[0]=0; B1=Pz(w); w[0]=1; A1=Pz(w)-B1; Del=(B1*np.conj(A1)).imag
    Qs=[]
    for j in range(1,n):
        cols=[V[:,k] for k in range(n)]; cols[0]=C[:,j]; cols[j]=D[:,j]; Qs.append(np.linalg.det(np.column_stack(cols)))
    worst["L2.1"]=max(worst["L2.1"],abs(Del-sum(b[j]*abs(Qs[j-1])**2 for j in range(1,n)))/max(1,Del))
    # 補題2(2): Q^2 = ∂1P ∂jP - P ∂1∂jP（複素点で）
    for j in range(1,n):
        def Pab(a,c):
            w=z.copy(); w[0]=a; w[j]=c; return Pz(w)
        p00,p10,p01,p11=Pab(0,0),Pab(1,0),Pab(0,1),Pab(1,1)
        d1=p10-p00; dj=p01-p00; d1j=p11-p10-p01+p00
        P0=Pab(z[0],z[j]); D1=d1+d1j*z[j]; Dj=dj+d1j*z[0]
        worst["L2.2"]=max(worst["L2.2"],abs(Qs[j-1]**2-(D1*Dj-P0*d1j))/max(1,abs(Qs[j-1])**2))
    # 補題4: Δ1 = Σ φ_{I,J}^2 Π β_I Π β_{not J}（I,J ⊂ {2..n}）
    s4=0; rest=list(range(1,n))
    for r in range(n-1):
        for I in itertools.combinations(rest,r):
            for J in itertools.combinations(rest,n-2-r):
                phi=np.linalg.det(np.column_stack([C[:,0],D[:,0]]+[C[:,i] for i in I]+[Dx[:,k] for k in J]))
                s4+=phi**2*np.prod(b[list(I)])*np.prod([b[k] for k in rest if k not in J])
    worst["L4"]=max(worst["L4"],abs(s4-Del)/max(1,Del))
    # 補題5(1): deg P = rank C（Λ を大きくして傾き）
    L1,L2=1e3,1e4; deg=np.log(abs(Pz(np.full(n,1j*L2)))/abs(Pz(np.full(n,1j*L1))))/np.log(10)
    worst["L5.1"]=max(worst["L5.1"],abs(deg-np.linalg.matrix_rank(C)))
print(n,cnt,{k:float(f"{v:.2e}") for k,v in worst.items()})
