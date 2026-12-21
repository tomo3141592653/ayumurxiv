"""tilt.py の混合から切り方を実際に引き、2点が別の端に入る割合 ÷ 距離 を数える（密度の式を使わない検算）。
使い方: tilt_mc.py FILE.npz 試行数 線分の長さ"""
import sys,ast,numpy as np
from tilt import cells_of,legv
import itertools
z=np.load(sys.argv[1]);M=int(z['M']);val=dict(zip([ast.literal_eval(s) for s in z['keys']],z['x']));T=int(float(sys.argv[2]));LEN=float(sys.argv[3])
legs=[tuple(map(int,t)) for t in z['legs']];lines=[tuple(map(int,t)) for t in z['lines']]
cells=cells_of(M);N=len(cells);tn={c:n for n,c in enumerate(cells)};perms=list(itertools.permutations(range(3)));CA=np.array(cells)/M
def get(kind,y,a,i,v):
    return max(0,val[min((kind,tn[tuple(sorted(tuple(w[p[b]] for b in range(3)) for w in cells[y]))],-1 if a<0 else p.index(a),p.index(i),tuple(v[p[b]] for b in range(3))) for p in perms)])
s3=3**.5;C=np.array([[0,1/s3],[-.5,-.5/s3],[.5,-.5/s3]]);rng=np.random.default_rng(5)
L={i:np.array([[get('L',y,-1,i,legv(i,s)) for s in legs] for y in range(N)]) for i in range(3)}
KL={(a,i):np.array([[get('KL',y,a,i,legv(i,s)) for s in legs] for y in range(N)]) for a in range(3) for i in range(3) if i!=a}
f=L[0].sum(1);k=[KL[a,(a+1)%3].sum(1) for a in range(3)]
HL=[]
for a in range(3):
    o=[]
    for p in lines:
        cf=[0]*3;cf[(a+1)%3],cf[(a+2)%3]=p;top=min(p)*M
        w=np.array([max(0.,val[min(('H',j,tuple(cf[q[b]] for b in range(3))) for q in perms)]) for j in range(top+1)],float);w[[0,-1]]/=2;o.append((np.array(cf),w))
    HL.append(o)
pY=f.sum();pc=k[0].sum()+sum(w.sum() for _,w in HL[0]);print('全質量',pY+1.5*pc)
cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
def draw(n,prob): return rng.choice(len(prob),n,p=prob/prob.sum())
def pts(y): return np.einsum('ni,nij->nj',rng.dirichlet([1,1,1],len(y)),CA[y])
def leg_end(Y,y,tab,i):
    """点 Y(重心座標) から出る脚の、辺 i の上の端"""
    P=tab[y]+1e-300;u=rng.random(len(y))[:,None]*P.sum(1,keepdims=True);s=np.minimum((P.cumsum(1)<u).sum(1),len(legs)-1);V=np.array([legv(i,t) for t in legs],float)[s]
    return Y+V*(Y[:,i]/-V[:,i])[:,None]
def inpoly(q,poly):
    """凸とは限らない四角形の内外（交差の数）"""
    c=np.zeros(len(q),bool)
    for j in range(len(poly)):
        a,b=poly[j],poly[j-1];m=(a[:,1]>q[:,1])!=(b[:,1]>q[:,1])
        with np.errstate(all='ignore'): c^=m&(q[:,0]<(b[:,0]-a[:,0])*(q[:,1]-a[:,1])/(b[:,1]-a[:,1])+a[:,0])
    return c
def corner(a,n):
    pr=np.r_[k[a].sum(),[w.sum() for _,w in HL[a]]];ty=draw(n,pr);y=draw(n,k[a]);Y=pts(y);b,c=(a+1)%3,(a+2)%3
    e1=leg_end(Y,y,KL[a,c],c);e2=leg_end(Y,y,KL[a,b],b);poly=[np.tile(C[a],(n,1)),e1@C,Y@C,e2@C]
    cf=np.zeros((n,3));lev=np.zeros(n)
    for j,(g,w) in enumerate(HL[a]):
        m=ty==j+1;n0=m.sum()
        if n0==0 or w.sum()==0: continue
        t=draw(n0,w)+rng.triangular(-1,0,1,n0);t=np.abs(t);top=len(w)-1;t=np.where(t>top,2*top-t,t);cf[m]=g;lev[m]=t
    def ins(q):
        bq=2*q@C.T+1/3;return np.where(ty==0,inpoly(q,poly),(bq*M*cf).sum(1)<lev)
    return ins
def pair(U,W,n):
    y=draw(n,f);Y=pts(y);E=[leg_end(Y,y,L[i],i) for i in range(3)]
    reg=[[np.tile(C[a],(n,1)),E[(a+2)%3]@C,Y@C,E[(a+1)%3]@C] for a in range(3)];isY=rng.random(n)<pY
    ins=[corner(a,n) for a in range(3)];k3=rng.integers(3,size=n);od=rng.random(n)<.5;a1=np.where(od,(k3+1)%3,(k3+2)%3);a2=3-k3-a1;r=np.arange(n)
    def lab(q):
        lY=np.where(inpoly(q,reg[0]),0,np.where(inpoly(q,reg[1]),1,2));I=np.stack([g(q) for g in ins],1)
        return np.where(isY,lY,np.where(I[r,a1],a1,np.where(I[r,a2],a2,k3)))
    return lab(U),lab(W)
rec=[]
for t in range(60):
    while True:
        b=rng.dirichlet([.6]*3);th=rng.random()*np.pi;U=b@C;W=U+LEN*np.array([np.cos(th),np.sin(th)])
        if t%6==0: b=np.array([1-rng.random()*(1-LEN),0,0]);b[1]=1-b[0];U=b@C*(1-1e-9);W=U+(C[0]-C[1])*LEN if b[0]+LEN<1 else U+(C[1]-C[0])*LEN
        if (2*W@C.T+1/3).min()>0: break
    l1,l2=pair(np.tile(U,(T,1)),np.tile(W,(T,1)),T);rec.append(((l1!=l2).mean()/LEN,U,W))
rec.sort(key=lambda r:-r[0]);print('最大',[round(r[0],4) for r in rec[:6]],'上限 %.6f'%z['best'])
for v,U,W in rec[:4]:
    c=np.mean([np.not_equal(*pair(np.tile(U,(T,1)),np.tile(W,(T,1)),T)).mean() for _ in range(20)])/LEN;print('引き直し %.4f → %.4f ±%.4f'%(v,c,(c/LEN/20/T)**.5))
for a in range(3):
    q=np.tile(C[a]*(1-1e-7),(20000,1));l,_=pair(q,q,20000);print('角',a,'→',np.bincount(l,minlength=3)/2e4)
