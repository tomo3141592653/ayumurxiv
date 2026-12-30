"""C↔D の速い入れ替わり: 平均の D だけ（論文 3.2 の模型、TrpD の超微細）と、両方の Trp の核を f と 1−f で縮めて置く模型を、二次で比べる。
使い方: fast_exchange.py <FAD核数> <Trp核数> [Δ] ; # no-test"""
import sys; sys.path.insert(0,'..')
from core import *; import pt2; from fastq import Qfast
a,b=int(sys.argv[1]),int(sys.argv[2]); d=float(sys.argv[3]) if len(sys.argv)>3 else 12.
B=field(); R=rotation_CtoD()[0][1]; A=nuclei('fad',a,False)
TC,TD=nuclei('trp',b,False),nuclei('trp',b,False,rot=R)
for f in (0,.1,.3,.5,1):
    Dm=f*DC+(1-f)*DD; row=[]
    for name,T in (('平均D・TrpD核',TD),('両方の核',[(f*t,I) for t,I in TC]+[((1-f)*t,I) for t,I in TD])):
        e=max(span(A,B),span(T,B)); q,nA,nB,N=Qfast(A,T,B,e+d,e+d+10); row.append(f'{name} 端{e:.1f} N={N} S={pt2.strength(q,Dm):.3e}')
    print(f'f={f:.1f}  '+'  |  '.join(row),flush=True)
