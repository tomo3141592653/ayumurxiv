"""転送行列の励起の性格を見る（浮動小数点）。モード n の固有ベクトルの2乗を重みにして
P3 = 面をはさむ上下の双対の値の差が 3（電荷3の磁束が面を抜ける）の確率（行で平均）、
層 l の |s|（min(s,6−s)、行と上下で平均）を出す。基底（n=0）との差でなく、そのモードの重みでの平均。
使い方: DEP=… excite.py Ly β r1,r2,… [ne]"""
import os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # asym.py, col.py, exact.py are from ayumuRxiv:2612.00028v3
from asym import setup,modes
from col import hat
N,q=6,3;D=int(os.environ.get('DEP','1'))
Ly=int(sys.argv[1]);b=float(sys.argv[2]);ne=int(sys.argv[4]) if len(sys.argv)>4 else 4
n=2*Ly*D;S=np.indices((N,)*n,dtype=np.int8).reshape(n,-1);ax=lambda y,t,l:(2*y+t)*D+l
m=2**Ly-1
for r in map(float,sys.argv[3].split(',')):
    col,end,T,P=setup(N,q,Ly,hat(N,b),hat(N,b*r));lam,psi,s=modes(col,T,P,m,ne)
    out=[]
    for k in range(1,ne):
        w=psi[:,k]**2;w/=w.sum()
        p3=np.mean([w@(((S[ax(y,0,0)]-S[ax(y,1,0)])%N)==3) for y in range(Ly)])
        lay=[np.mean([w@np.minimum(S[ax(y,t,l)]%N,(-S[ax(y,t,l)])%N) for y in range(Ly) for t in(0,1)]) for l in range(D)]
        out.append(f"λ{k}/λ0={lam[k]/lam[0]:.5f} P3={p3:.2f} |s|層={'/'.join(f'{x:.2f}' for x in lay)}")
    print(f"DEP={D} Ly={Ly} β={b} r={r}: "+"  ".join(out),flush=True)
