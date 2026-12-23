"""強結合の命題の係数の検算。平面 3x2、上下1層の双対スピン、箱の外はスピン0（自由境界）。整数で全数和。
ボンドの重み u_0=1, u_{±1}=1/M（Z3）。Δ=W(C+i+j)W(C)/W(C+i)W(C+j)-1 を u^E* で割って 2|M| と比べる。"""
import numpy as np,sys
from fractions import Fraction
N=3;Lx,Ly=3,2;n=Lx*Ly;S=np.indices((N,)*n).reshape(n,-1);I=lambda x,y:x*Ly+y
def run(M):
    w=np.array([M]+[1]*(N-1),dtype=object)          # 各ボンド M 倍
    b=np.array([1]*S.shape[1],dtype=object)
    for x in range(Lx):
        for y in range(Ly):
            s=S[I(x,y)]
            for X,Y in((x+1,y),(x,y+1)):b=b*w[(s-S[I(X,Y)])%N if X<Lx and Y<Ly else s]
            for X,Y in((x-1,y),(x,y-1)):
                if X<0 or Y<0:b=b*w[s]
            b=b*w[s]                                  # 上（下）の外へ
    def Z(A):
        v=b.reshape((N,)*n)
        for k in range(n):
            q=int(divmod(k,Ly) in A);v=np.moveaxis(v,k,0)
            v=np.stack([sum(w[(a-c-q)%N]*v[c] for c in range(N)) for a in range(N)]);v=np.moveaxis(v,0,k)
        return int((v.ravel()*b).sum())
    for nm,i,j,C,E,m in(("隣",(0,0),(1,0),set(),6,1),("間が C",(0,0),(2,0),{(1,0)},8,1),("対角、角が C",(0,0),(1,1),{(1,0),(0,1)},8,3),("2つ離れ",(0,0),(2,0),set(),10,1),("対角",(0,0),(1,1),set(),10,2)):
        d=Fraction(Z(C|{i,j})*Z(C),Z(C|{i})*Z(C|{j}))-1
        print(f"u=1/{M} {nm}: Δ/u^{E} = {float(d*M**E):.5f}  予想 {2*m}",flush=True)
for M in(20,100,1000):run(M)
