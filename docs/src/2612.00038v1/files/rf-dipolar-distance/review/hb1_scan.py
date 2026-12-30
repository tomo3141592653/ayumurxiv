"""TrpD の β 水素 HB1 の等方結合だけを TrpC の値の c 倍にしたとき（側鎖の向きが違う場合の目安）、端の上 Δ–Δ+10 MHz の二次の強さと C/D 比。
窓は各模型の端 max(ν_FAD, ν_Trp) から測る。使い方: hb1_scan.py <FAD核数> <Trp核数> [Δ] ; # no-test"""
import sys; sys.path.insert(0,'..')
from core import *; import pt2; from fastq import Qfast
a,b=int(sys.argv[1]),int(sys.argv[2]); d=float(sys.argv[3]) if len(sys.argv)>3 else 12.
B=field(); R=rotation_CtoD()[0][1]; A=nuclei('fad',a,False); h=order('trp').index('HB1'); assert h<b
TC=nuclei('trp',b,False); e=max(span(A,B),span(TC,B)); qc=Qfast(A,TC,B,e+d,e+d+10)[0]; sc=pt2.strength(qc,DC)
print(f'C: 端 {e:.1f} S={sc:.3e}',flush=True)
for c in (0.6,0.8,1.0,1.2,1.4):
    T=nuclei('trp',b,False,rot=R); t,I=T[h]; iso=np.trace(t)/3; T[h]=(t+(c-1)*iso*np.eye(3),I)
    ed=max(span(A,B),span(T,B)); sd=pt2.strength(Qfast(A,T,B,ed+d,ed+d+10)[0],DD)
    print(f'c={c:.1f} HB1 等方 {c*iso:.1f} MHz  D: 端 {ed:.1f} S={sd:.3e}  C/D={sc/sd:.3f}',flush=True)
