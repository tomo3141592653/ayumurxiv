"""上限の証明書: 三角形の確率的な切り方の混合で、どの点・どの向きでも切れる密度 ≤ c とする。すると T ≤ c·E。
 切り方: Y(y)  点 y から3辺へ垂線（密度 f）
         K_a(y) 点 y から角 a の両隣の辺へ垂線、角 a を四角に落とす（密度 k）
         H_a(t) 角 a を対辺に平行な線で落とす（高さ t の密度 h、折れ線）
         S_a(s) 角 a から辺の上を s 進んだ点から、向かいの辺へ垂直な直線で角 a を落とす（K_a の y が辺に乗ったもの。密度 q、折れ線）
         B_a(s) K_a の y が角 a の二等分線に乗ったもの（高さ s の密度 u、折れ線）
   角を落とすのは2つの角で同時に行い、残りを3つ目の端にする（重なりは先の角を優先、境界は増えない）
 f,k は M×M の小三角形の上で一定とする。垂線の方向の積分 F_i は小三角形を3本の中線で割った6つの上で一次、
 切れる密度はその凸関数なので、その6つの頂点で（内側から近づいた値で）最大になる。
使い方: upper.py M [families=YKHSB] [保存先]"""
import sys, numpy as np, itertools
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, lil_matrix
M=int(sys.argv[1]); fam=sys.argv[2] if len(sys.argv)>2 else 'YKHSB'
s3=3**.5; alt=s3/2
C=np.array([[0,1/s3],[-.5,-.5/s3],[.5,-.5/s3]])       # 角 0,1,2
nu=-C*s3                                               # 対辺 a へ向く単位ベクトル ν_a
# 小三角形: 重心座標×M の3頂点（整数）
cells=[]
for i in range(M):
    for j in range(M-i):
        l=M-1-i-j
        cells.append(((i+1,j,l),(i,j+1,l),(i,j,l+1)))
        if l>=1: cells.append(((i,j+1,l),(i+1,j,l),(i+1,j+1,l-1)))
cells=[tuple(sorted(c)) for c in cells]; idx={c:n for n,c in enumerate(cells)}; N=len(cells)
assert N==M*M
perms=list(itertools.permutations(range(3)))           # π: 座標の置き換え
act=lambda c,p: tuple(sorted(tuple(v[p[a]] for a in range(3)) for v in c))
orb=np.full(N,-1); nf=0
for n,c in enumerate(cells):
    if orb[n]<0:
        for p in perms: orb[idx[act(c,p)]]=nf
        nf+=1
korb=np.full((3,N),-1); nk=0                           # K_a の密度: a を固定する折り返しで対称、回転で移す
for n,c in enumerate(cells):
    if korb[0,n]<0:
        for p in perms:                                # p は新しい座標 a に古い座標 p[a] を入れる
            korb[p.index(0),idx[act(c,p)]]=nk
        nk+=1
V=np.array([[np.array(v)/M@C for v in c] for c in cells])      # N,3,2
area=(s3/4)/M**2
reps=[next(n for n in range(N) if orb[n]==o) for o in range(nf)]
pts=[];inner=[]
for n in reps:
    v=np.array(cells[n],float); g=v.mean(0)
    for a in range(3):
        for b in range(3):
            if a!=b:
                tri=[v[a],(v[a]+v[b])/2,g]; m=sum(tri)/3
                for q in tri: pts.append(q/M); inner.append(m/M)
bary=np.array(pts);binn=np.array(inner);key=np.round(np.c_[bary*6*M,np.sign(np.round(binn[:,[0,1,2]]-binn[:,[1,2,0]],9))],6)
_,u=np.unique(key,axis=0,return_index=True); bary=bary[u];binn=binn[u];pts=bary@C;P=len(pts)
hat=lambda t:np.maximum(0,1-np.abs(np.asarray(t)[:,None]*M-np.arange(M+1)[None]))   # 節点 j/M の折れ線
def chord(d):
    """{z - t d, t>=0} と各小三角形の共通部分の長さ"""
    lo=np.zeros((P,N)); hi=np.full((P,N),9.)
    for e in range(3):
        a,b,c=V[:,e],V[:,(e+1)%3],V[:,(e+2)%3]
        nrm=np.stack([-(b-a)[:,1],(b-a)[:,0]],1); sg=np.sign(((c-a)*nrm).sum(1)); nrm*=sg[:,None]
        g0=pts@nrm.T-(a*nrm).sum(1)[None]; g1=-(nrm@d)[None]   # g0+t g1>=0
        with np.errstate(divide='ignore',invalid='ignore'): t=-g0/g1
        pos=np.broadcast_to(g1>1e-12,t.shape); neg=np.broadcast_to(g1<-1e-12,t.shape)
        lo=np.where(pos,np.maximum(lo,t),lo); hi=np.where(neg,np.minimum(hi,t),hi)
        hi=np.where(~pos&~neg&(g0<0),-1,hi)
    return np.maximum(hi-lo,0)
oh=nf+nk; os_=oh+M+1; ob=os_+M+1; MB=3*M//2+1; nv=ob+MB+1   # 二等分線の節は p=j/2M（小三角形の中線に合わせる。M は偶数）
assert M%2==0
#         # f,k,h,q,u,c
F=np.zeros((3,P,nv)); G=np.zeros((3,P,nv))
for i in range(3):
    L=chord(nu[i])
    for o in range(nf): F[i][:,o]=L[:,orb==o].sum(1)
    for a in range(3):
        if a!=i:
            np.add.at(F[i].T,nf+korb[a],L.T)            # K_a の足は辺 i≠a へ
            b=3-a-i                                      # 辺 i は角 a と b を結ぶ。S_a は辺 ab' (b'=i) の上の点から辺 i へ
            # 角 a から辺 i に沿った座標 p=<z-C_a, C_b-C_a>。辺 (a,i) 上の s の点の p は s/2
            p=(pts-C[a])@(C[b]-C[a]); F[i][:,os_:os_+M+1]+=hat(2*p)/.5*.5     # 幅 ds に対し間隔 ds/2、2方向で半分ずつ
            # 二等分線上、高さの割合 s（高さ s·alt）の点の p は s·alt/2·... = s*3/4
            on=binn[:,b]>binn[:,i]                       # 二等分線より辺 i の側（= 角 b に近い側）
            F[i][:,ob:ob+MB]+=np.maximum(0,1-np.abs(p[:,None]*2*M-np.arange(MB)))*on[:,None]/(3/4)
    G[i][:,oh:oh+M+1]=hat(1-bary[:,i])/alt
mass=np.zeros(nv); cor=np.zeros(nv)
for o in range(nf): mass[o]=(orb==o).sum()*area
for o in range(nk): cor[nf+o]=(korb[0]==o).sum()*area
w1=np.ones(M+1)/M; w1[[0,-1]]/=2
for o in (oh,os_): cor[o:o+M+1]=w1
cor[ob:ob+MB]=2/(3*M); cor[[ob,ob+MB-1]]/=2
# 向き e の扇ごとに符号が一定: Σ F_i|e×ν_i| + Σ G_a|e·ν_a| = e·w
rot=lambda v:np.array([-v[1],v[0]])
W=[]                                                    # (扇の w ベクトルの係数)
for s in range(6):
    th=np.pi/12+s*np.pi/6; e0=np.array([np.cos(th),np.sin(th)])
    w=np.zeros((P,nv,2))
    for i in range(3):
        r=rot(nu[i]); w+=F[i][:,:,None]*(r*np.sign(r@e0)); w+=G[i][:,:,None]*(nu[i]*np.sign(nu[i]@e0))
    W.append((th,w))
rows=[]
for th,w in W:
    for d in np.linspace(-np.pi/12,np.pi/12,7):
        r=w@np.array([np.cos(th+d),np.sin(th+d)]); r[:,-1]=-1; rows.append(r)
A=np.concatenate(rows); A[np.abs(A)<1e-13]=0
Aeq=(mass+cor*1.5)[None]                                # Y の質量 + 角あたり質量×3/2 = 1
bd=[(0,None) if 'Y' in fam else (0,0)]*nf+[(0,None) if 'K' in fam else (0,0)]*nk+[(0,None) if 'H' in fam else (0,0)]*(M+1)+[(0,None) if 'S' in fam else (0,0)]*(M+1)+[(0,None) if 'B' in fam else (0,0)]*MB+[(0,None)]
c=np.zeros(nv);c[-1]=1
r=linprog(c,A_ub=csr_matrix(A),b_ub=np.zeros(len(A)),A_eq=Aeq,b_eq=[1],bounds=bd,method='highs-ipm')
x=np.maximum(r.x,0); x[:-1]/=(Aeq@x)[0]
y=x.copy();y[-1]=0
true=max(np.linalg.norm(np.einsum('pvk,v->pk',w,y),axis=1).max() for _,w in W)
ms=[mass@x]+[1.5*cor[a:b]@x[a:b] for a,b in ((nf,oh),(oh,os_),(os_,ob),(ob,nv-1))]
print(f'M={M} {fam} LP={r.x[-1]:.6f} 上限={true:.6f} 質量 '+' '.join(f'{n}={m:.4f}' for n,m in zip('YKHSB',ms)),flush=True)
if len(sys.argv)>3: np.savez(sys.argv[3],x=x,M=M,orb=orb,korb=korb,cells=np.array(cells))
