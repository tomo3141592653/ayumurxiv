"""upper.py の解を有理数に丸め、T ≤ c·E の証明書として整数だけで検査する（upper.py の式は使わない）。
長さの単位: 重心座標は 1/(6M)。ν_i 方向に 高さ×t 進むと β_i は t 減り、ほかは t/2 増える。
使い方: verify_upper.py FILE.npz"""
import sys,itertools,numpy as np
from fractions import Fraction as Q
z=np.load(sys.argv[1]);x=z['x'];M=int(z['M']);orb=z['orb'];korb=z['korb'];cells=z['cells'].astype(np.int64)
N=len(cells);nf=orb.max()+1;nk=korb.max()+1;U=6*M;S=10**9;MB=3*M//2+1
I=lambda v:np.rint(np.asarray(v)*S).astype(np.int64)
s3=3**.5;ar=s3/4/M**2
f=I(x[:nf]*ar)[orb]; k=[I(x[nf:nf+nk]*ar)[korb[a]] for a in range(3)]      # 小三角形ごとの質量
o=nf+nk;h,q,u=I(x[o:o+M+1]),I(x[o+M+1:o+2*M+2]),I(x[o+2*M+2:o+2*M+2+MB])   # 折れ線の節の値（s あたり）
assert min(f.min(),min(t.min() for t in k),h.min(),q.min(),u.min())>=0
# 全質量 = Y + (3/2)(角 a の質量)。角 a の質量は a によらない
line=lambda v,st:st*(Q(int(v.sum()))-Q(int(v[0]+v[-1]),2))
km={int(t.sum()) for t in k};assert len(km)==1
tot=int(f.sum())+Q(3,2)*(km.pop()+line(h,Q(1,M))+line(q,Q(1,M))+line(u,Q(2,3*M)))
# 小三角形は重心座標の範囲 lo<=β<=hi（整数/M）で書ける
lo=cells.min(1)*6;hi=cells.max(1)*6
assert len({tuple(map(tuple,c)) for c in cells})==M*M and all((c.sum(1)==M).all() and (c>=0).all() and ((c.max(0)-c.min(0))==1).all() for c in cells)
# 対称な点は省かず、全部の小三角形を調べる
def chord(P,i):
    """点 P(整数/U) から −ν_i 方向の半直線と小三角形の共通部分の長さ（単位 高さ/U）。−ν_i 方向: β_i は +t、ほかは −t/2"""
    b,c=(i+1)%3,(i+2)%3
    t0=np.maximum(0,np.maximum(lo[:,i]-P[i],np.maximum(2*(P[b]-hi[:,b]),2*(P[c]-hi[:,c]))))
    t1=np.minimum(hi[:,i]-P[i],np.minimum(2*(P[b]-lo[:,b]),2*(P[c]-lo[:,c])))
    return np.maximum(t1-t0,0)
def hat(v,num,den,vals):
    """節 j/den の折れ線 vals の、num/v での値 ×1（分数）"""
    t=Q(num*den,v);j=int(t);r=t-j
    if j>=len(vals): return Q(0)
    return int(vals[j])*(1-r)+(int(vals[j+1])*r if j+1<len(vals) else 0)
leg=[f+sum(k[a] for a in range(3) if a!=i) for i in range(3)]
cache={}
def rates(P,m):
    """P での脚の密度 F_i（有理数 ÷S）と直線の密度 G_a·(√3/2)。m はどちら側から近づくか"""
    F=[];G=[]
    for i in range(3):
        key=(P,i)
        if key not in cache: cache[key]=int((chord(P,i)*leg[i]).sum())
        F_i=Q(cache[key],U)*2*M*M                       # 質量/面積×長さ = m·4M²/√3 · r·√3/2
        for a in range(3):
            if a==i: continue
            b=3-a-i;p=2*P[b]+P[i]                       # p=β_b+β_i/2 （単位 1/(2U)）
            F_i+=hat(2*U,2*p,M,q)                       # S_a: 辺の上の点 s=2p
            if m[b]>m[i]: F_i+=Q(4,3)*hat(2*U,p,2*M,u)  # B_a: p=3s/4、節は p=j/2M
        F.append(F_i);G.append(hat(U,U-P[i],M,h))
    return F,G
# |Σ s_i F_i rotν_i + Σ t_a G'_a ν_a|²、G'=2G/√3。rotν_i·ν_a = 0 (a=i), ±√3/2（a=i+1 と i+2 で逆符号）
def top(F,G):
    best=0
    for s in itertools.product((1,-1),repeat=3):
        A=[s[i]*F[i] for i in range(3)]
        X=sum(a*a for a in A)-A[0]*A[1]-A[1]*A[2]-A[0]*A[2]
        for t in itertools.product((1,-1),repeat=3):
            if t[0]<0: continue
            B=[t[i]*G[i] for i in range(3)]
            Y=Q(4,3)*(sum(b*b for b in B)-B[0]*B[1]-B[1]*B[2]-B[0]*B[2])
            XY=sum(A[i]*(B[(i+1)%3]-B[(i+2)%3]) for i in range(3))
            best=max(best,X+Y+2*XY,X+Y-2*XY)
    return best
worst=Q(0);n=0;done={}
for c in cells:
    v=[tuple(int(t)*6 for t in w) for w in c];g=tuple(sum(w[a] for w in v)//3 for a in range(3))
    for a,b in itertools.permutations(range(3),2):
        e=tuple((v[a][j]+v[b][j])//2 for j in range(3));tri=(v[a],e,g);m=tuple(sum(w[j] for w in tri) for j in range(3))
        sd=tuple(np.sign([m[0]-m[1],m[1]-m[2],m[2]-m[0]]))
        for P in tri:
            if (P,sd) in done: continue
            done[P,sd]=1;n+=1
            worst=max(worst,top(*rates(P,m)))
c2=worst/tot**2
r=int(float(c2)**.5*10**6)+1
while Q(r,10**6)**2<c2: r+=1
print(f'M={M} 調べた点 {n} 個。T ≤ c·E が c = {r}/1000000 で成り立つ（c² の値 ≈ {float(c2):.9f}、整数の計算）')
