"""定理 B の要の検算。
(1) 2写しの入れ替えの恒等式: Z11 Z00 - Z10 Z01 = (e_i と e_j が同じ2写しクラスターに入る対だけの和)。Z3 の小さい箱で全列挙（浮動小数でなく Z[ω] の整数、z=1/7 を分母払い）
(2) N>=4 の奇成分: |psi_-(t)|^2 = 2 I0(4t)^2 (I0(4t)^2-I1(4t)^2)"""
import itertools,numpy as np
def box(X,Y,H):
    V=list(itertools.product(range(X),range(Y),range(H)));E=[]
    for v in V:
        for a in range(3):
            u=list(v);u[a]+=1;u=tuple(u)
            if u in set(V):E.append((v,u))
    return V,E
def flows(V,E):
    # 全域木を取り、木でない辺の値から決める
    idx={v:k for k,v in enumerate(V)};B=np.zeros((len(V),len(E)),int)
    for k,(a,b) in enumerate(E):B[idx[a],k]=-1;B[idx[b],k]=1
    A=B%3;piv=[];r=0
    for c in range(len(E)):
        p=[i for i in range(r,len(V)) if A[i,c]]
        if not p:continue
        A[[r,p[0]]]=A[[p[0],r]];A[r]=A[r]*A[r,c]%3
        for i in range(len(V)):
            if i!=r:A[i]=(A[i]-A[i,c]*A[r])%3
        piv.append(c);r+=1
    free=[c for c in range(len(E)) if c not in piv];out=[]
    for f in itertools.product(range(3),repeat=len(free)):
        J=np.zeros(len(E),int);J[free]=f;J[piv]=(-A[:r][:,free]@np.array(f,int))%3;out.append(J)
    return out
def mul(p,q):a,b=p;c,d=q;return a*c-b*d,a*d+b*c-b*d
W=[(1,0),(0,1),(-1,-1)]
for (X,Y,H),ij in(((2,2,2),(((0,0,0),(0,0,1)),((1,1,0),(1,1,1)))),((2,2,2),(((0,0,0),(0,0,1)),((1,0,0),(1,0,1)))),((3,1,3),(((0,0,0),(0,0,1)),((2,0,0),(2,0,1)))),((3,1,3),(((0,0,0),(0,0,1)),((2,0,1),(2,0,2))))):
    V,E=box(X,Y,H);F=flows(V,E);n=len(E);ei,ej=(E.index(e) for e in ij);S=[[E[k] for k in range(n) if J[k]] for J in F]
    # q は i, j のほか、平面を貫く他の辺ひとつにも載せて一般の位相にする
    oth=[k for k,(a,b) in enumerate(E) if a[2]==0 and b[2]==1 and k not in(ei,ej)][:1]
    def wt(J,qi,qj):
        s=int(np.count_nonzero(J));p=(qi*J[ei]+qj*J[ej]+sum(J[k] for k in oth))%3;m=7**(n-s);return W[p][0]*m,W[p][1]*m
    w={q:[wt(J,*q) for J in F] for q in itertools.product((0,1),repeat=2)};Z={q:tuple(map(sum,zip(*w[q]))) for q in w}
    L=mul(Z[1,1],Z[0,0]);Rr=mul(Z[1,0],Z[0,1]);lhs=(L[0]-Rr[0],L[1]-Rr[1])
    rhs=[0,0];cnt=0
    for a in range(len(F)):
        for b in range(len(F)):
            par={}
            def f(x):
                while par.setdefault(x,x)!=x:x=par[x]
                return x
            for u,v in S[a]+S[b]:par[f(u)]=f(v)      # 写し1と2の辺を重ねた連結成分＝2写しクラスター
            if ij[0][0] in par and ij[1][0] in par and any(e==ij[0] for e in S[a]+S[b]) and any(e==ij[1] for e in S[a]+S[b]) and f(ij[0][0])==f(ij[1][0]):
                cnt+=1;p=mul(w[1,1][a],w[0,0][b]);q=mul(w[1,0][a],w[0,1][b]);rhs[0]+=p[0]-q[0];rhs[1]+=p[1]-q[1]
    print(f"(1) 箱{X}x{Y}x{H} 磁束の配置 {len(F)}: 左辺 {lhs} 残した項の和 {tuple(rhs)} 一致={lhs==tuple(rhs)}（対 {len(F)**2} のうち {cnt}）",flush=True)
