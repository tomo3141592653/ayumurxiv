"""上限の証明書（脚を傾けた版）。脚と直線の向きを、格子の点から点への方向だけに選ぶ。すると折れ目が全部「格子の点を通る線」に乗り、
小三角形の中でそれらの線が作る分割の頂点（どの小三角形でも同じ配置）だけを調べれば、切れる密度の最大が正確に分かる。
座標は重心座標×M。脚: 辺 i へ向く v（i 成分 −(s+t)、ほかは s,t）。直線: 角 a を pβ_b+qβ_c = 一定 で落とす。
1次形式 ℓ の長さ^2 = (4/3)(p²−pq+q²)（格子の辺を1として）。
使い方: tilt.py M 脚の比 直線の比 出力.npz   例: tilt.py 8 1:1,1:2 1:1,3:2,2:1 out.npz"""
import sys,time,itertools,numpy as np
from math import gcd
from fractions import Fraction as Fr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def both(s):
    o=[]
    for w in s.split(','):
        a,b=map(int,w.split(':'));o+=[(a,b)]+([(b,a)] if a!=b else [])
    return o
def cells_of(M):
    c=[]
    for i in range(M):
        for j in range(M-i):
            l=M-1-i-j;c.append(((i+1,j,l),(i,j+1,l),(i,j,l+1)))
            if l>=1: c.append(((i,j+1,l),(i+1,j,l),(i+1,j+1,l-1)))
    return [tuple(sorted(t)) for t in c]
def form(v):
    """方向 v（重心座標の変化）の線を水平線とする1次形式 (p,q)=pβ_1+qβ_2（符号は正規化）"""
    p,q=v[2],-v[1];g=gcd(p,q);p//=g;q//=g
    return (p,q) if (p>0 or (p==0 and q>0)) else (-p,-q)
def legv(i,st):
    v=[0]*3;v[i]=-(st[0]+st[1]);v[(i+1)%3],v[(i+2)%3]=st;return tuple(v)
def linev(a,pq):   # pβ_b+qβ_c=一定 の方向（b=a+1,c=a+2）
    v=[0]*3;v[(a+1)%3]=pq[1];v[(a+2)%3]=-pq[0];v[a]=pq[0]-pq[1];return tuple(v)
def forms_of(legs,lines):
    F={form(legv(i,s)) for i in range(3) for s in legs}|{form(linev(a,p)) for a in range(3) for p in lines}|{(1,0),(0,1),(1,1)}
    return sorted(F,key=lambda f:np.arctan2((2*f[1]-f[0])/3**.5,f[0])%np.pi)      # ユークリッドの角度順
def arrangement(forms):
    """上向き (0,0),(1,0),(0,1) と下向き (1,0),(0,1),(1,1) の小三角形の中の、線の交点（座標は (β_1,β_2)）"""
    out=[]
    for dn in (0,1):
        V=[(1,0),(0,1),(1,1)] if dn else [(0,0),(1,0),(0,1)];S=set(V)
        L=[(f,k) for f in forms for k in range(min(f[0]*x+f[1]*y for x,y in V),max(f[0]*x+f[1]*y for x,y in V)+1)]
        for (f,k),(g,m) in itertools.combinations(L,2):
            d=f[0]*g[1]-f[1]*g[0]
            if d==0: continue
            x,y=Fr(k*g[1]-f[1]*m,d),Fr(f[0]*m-k*g[0],d)
            if (x+y>=1 and x<=1 and y<=1) if dn else (x>=0 and y>=0 and x+y<=1): S.add((x,y))
        out.append(sorted(S))
    return out
def base(c):
    """小三角形の基準点と向き（β_1,β_2 の座標で）"""
    s=sum(c[k][1]+c[k][2] for k in range(3));x=min(v[1] for v in c);y=min(v[2] for v in c)
    return x,y,int(s-3*(x+y)==4)
if __name__=='__main__':
    M=int(sys.argv[1]);legs=both(sys.argv[2]);lines=both(sys.argv[3]);t0=time.time()
    cells=cells_of(M);idx={c:n for n,c in enumerate(cells)};N=len(cells);forms=forms_of(legs,lines);fi={f:n for n,f in enumerate(forms)};nF=len(forms)
    perms=list(itertools.permutations(range(3)))
    pc=np.array([[idx[tuple(sorted(tuple(v[p[a]] for a in range(3)) for v in c))] for c in cells] for p in perms])
    arr=arrangement(forms);reps=[n for n in range(N) if pc[:,n].min()==n]
    S=set()
    for n in reps:
        x,y,dn=base(cells[n])
        for u,w in arr[dn]: S.add((x+u,y+w))
    B=np.array([(M-float(x)-float(y),float(x),float(y)) for x,y in S]);P=len(B)
    orbit={}
    def var(kind,y,a,i,v):
        o=[]
        for g,p in enumerate(perms):
            im=lambda a:-1 if a<0 else p.index(a)
            o.append((kind,-1 if y<0 else int(pc[g][y]),im(a),im(i),tuple(v[p[b]] for b in range(3)) if v else ()))
        r=min(o);return orbit.setdefault(r,len(orbit))
    lo=np.array([np.min(c,0) for c in cells],float);hi=np.array([np.max(c,0) for c in cells],float)
    def chord(v):
        t0=np.zeros((P,N));t1=np.full((P,N),9e9)
        for j in range(3):
            if v[j]==0: continue
            a=(B[:,j][:,None]-lo[None,:,j])/v[j];b=(B[:,j][:,None]-hi[None,:,j])/v[j]
            t0=np.maximum(t0,np.minimum(a,b));t1=np.minimum(t1,np.maximum(a,b))
        return np.maximum(t1-t0,0)
    trip=[]   # (形式, 変数の列, 行列)
    for i in range(3):
        for s in legs:
            v=legv(i,s);ch=chord(v);sc=2*abs(gcd(v[1],v[2]))       # 密度 2m、|det(v,e)| = gcd·|ℓ(e)|
            trip.append((fi[form(v)],[var('L',y,-1,i,v) for y in range(N)],ch*sc))
            for a in range(3):
                if a!=i: trip.append((fi[form(v)],[var('KL',y,a,i,v) for y in range(N)],ch*sc))
    Hm={}
    for a in range(3):
        for p in lines:
            v=linev(a,p);g=gcd(*p);top=min(p)*M;val=p[0]*B[:,(a+1)%3]+p[1]*B[:,(a+2)%3]
            J=np.arange(top+1);h=np.maximum(0,1-np.abs(val[:,None]-J))
            cf=[0]*3;cf[(a+1)%3],cf[(a+2)%3]=p
            vs=[var('H',-1,a,int(j)+10,tuple(cf)) if False else orbit.setdefault(min(('H',int(j),tuple(cf[q[b]] for b in range(3))) for q in perms),len(orbit)) for j in J]
            if a==0:
                for j in J: Hm[vs[j]]=Hm.get(vs[j],0)+(.5 if j in (0,top) else 1)
            trip.append((fi[form(v)],vs,h))
    fv=[var('f',y,-1,-1,()) for y in range(N)];kv=[var('k',y,0,-1,()) for y in range(N)]
    nv=len(orbit)+1;R=np.zeros((P,nF,nv),np.float32)
    for f,vs,m in trip:
        T=np.zeros((nv,P));np.add.at(T,np.array(vs),m.T);R[:,f]+=T.T*M
    W=np.array([(2/3**.5*(f[0]-f[1]/2),f[1]) for f in forms]);W0=W.copy();assert np.allclose((W**2).sum(1),[4/3*(p*p-p*q+q*q) for p,q in forms])
    W[W[:,1]<-1e-12]*=-1                                            # 角度を [0,π) にそろえる
    an=np.arctan2(W[:,1],W[:,0])%np.pi;o=np.argsort(an);sg=np.array([[1 if r>=k else -1 for r in range(nF)] for k in range(nF)])
    SW=np.zeros((nF,nF,2));
    for k in range(nF): SW[k,o]=W[o]*sg[k][:,None]
    eq=[];b=[];r=np.zeros(nv)
    for y in range(N): r[fv[y]]+=1;r[kv[y]]+=1.5
    for v,m in Hm.items(): r[v]+=1.5*m
    eq.append(r);b.append(1);done=set()
    for y in range(N):
        for kind,base_,ii in (('L',fv,(0,1,2)),('KL',kv,(1,2))):
            for i in ii:
                r=np.zeros(nv);r[base_[y]]-=1
                for s in legs: r[var(kind,y,-1 if kind=='L' else 0,i,legv(i,s))]+=1
                t=tuple(r)
                if t not in done: done.add(t);eq.append(r);b.append(0)
    assert len(orbit)+1==nv
    c=np.zeros(nv);c[-1]=1;A=[]
    rng=np.random.default_rng(0)
    def add(p,k,u): A.append(np.concatenate([np.einsum('rf,rfv->rv',SW[k]@u if np.ndim(k)==0 else np.einsum('rfd,rd->rf',SW[k],u),R[p][:,:,:-1]),-np.ones((len(p),1))],1))
    vpt=np.arange(P)
    for k in range(0,nF,max(1,nF//6)):
        u=SW[k].sum(0);u/=np.linalg.norm(u);q=rng.choice(P,min(P,1200),replace=False);add(q,np.full(len(q),k),np.tile(u,(len(q),1)))
    print(f'M={M} 脚{legs} 直線{lines} 向き{nF} 変数{nv} 点{P}（小三角形あたり {len(arr[0])},{len(arr[1])}） 準備{time.time()-t0:.0f}s',flush=True)
    best=9
    for it in range(60):
        AA=np.concatenate(A);r=linprog(c,A_ub=csr_matrix(AA),b_ub=np.zeros(len(AA)),A_eq=csr_matrix(np.array(eq)),b_eq=b,bounds=(0,None),method='highs-ipm' if len(AA)>2000 else 'highs')
        assert r.status==0,r.message
        x=np.maximum(r.x,0);rt=np.einsum('pfv,v->pf',R[:,:,:-1],x[:-1]);V=np.einsum('pf,kfd->pkd',rt,SW);nm=np.linalg.norm(V,axis=2);top=nm.max()
        if top<best: best=top;bx=x.copy()
        if it%4==0 or top<r.fun+2e-4: print(f'  {it} 下={r.fun:.6f} 上={top:.6f} 最良={best:.6f} 行{len(AA)} {time.time()-t0:.0f}s',flush=True)
        if best<r.fun+2e-4 or time.time()-t0>float(sys.argv[5] if len(sys.argv)>5 else 400): break
        # 今の解で余っている行を捨て、破っている行を足す
        if len(AA)>6000: sl=AA@r.x;A=[AA[sl>-.02]]
        k=nm.argmax(1);m=nm.max(1);q=np.argsort(-m);q=q[m[q]>r.fun+5e-5][:2500];u=V[q,k[q]]/m[q][:,None];add(q,k[q],u)
    keys=sorted(orbit,key=orbit.get)
    np.savez(sys.argv[4],x=bx,M=M,legs=np.array(legs),lines=np.array(lines),keys=np.array([repr(k) for k in keys]),best=best)
    print(f'M={M} 上限（小数の計算） {best:.6f}')
