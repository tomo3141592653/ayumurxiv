"""向きの幅: (1) 天然 FAD3·Trp3 の exact を3成分の和と磁場に垂直な2成分で 24 本 (2) RF を垂直2成分に限った二次の式を大きい模型で。# no-test"""
from fastq import *
import fastq; B=field(); R=rotation_CtoD()[0][1]; A=nuclei('fad',3,False); o={}
for nm,rot,r in (('C',None,1.7594),('D',R,2.1251)):
    T=nuclei('trp',3,False,rot=rot); e=max(span(A,B),span(T,B)); v=[]
    for n in ns[:24]:
        H,SA,SB=pair(A,T,point_dipole(r,n),B); w,V=np.linalg.eigh(H.toarray()); f=w[None]-w[:,None]; m=(f>e+12)&(f<=e+22); v.append([(np.abs(V.conj().T@((SA[p]+SB[p])@V))**2)[m].sum()/len(w) for p in range(3)])
    o[nm]=np.array(v)
for l,g in (('3成分',lambda x:x.sum(1)),('垂直2成分',lambda x:x[:,:2].sum(1)/2)):
    c,x=g(o['C']),g(o['D']); print('exact 天然 FAD3·Trp3 24本',l,'C %.2e–%.2e (%.2f) D %.2e–%.2e (%.2f) C最小/D最大 %.2f'%(c.min(),c.max(),c.max()/c.min(),x.min(),x.max(),x.max()/x.min(),c.min()/x.max()),flush=True)
g0=fastq.gram
def g2(*a,**k): G=g0(*a,**k); G[2]=0; return G      # RF の z 成分を落とす
fastq.gram=g2
for a,b in ((3,3),(4,3),(5,4),(6,5),(7,6)):
    z=[]
    for rot,D,r in ((None,DC,1.7594),(R,DD,2.1251)):
        A,T=nuclei('fad',a,False),nuclei('trp',b,False,rot=rot); e=max(span(A,B),span(T,B)); q=Qfast(A,T,B,e+12,e+22)[0]/2; v=spread(q,r); z.append((pt2.strength(q,D),v.min(),v.max()))
    c,x=z; print(f'二次 垂直2成分 天然 FAD{a}·Trp{b} C {c[0]:.2e} D {x[0]:.2e} C/D {c[0]/x[0]:.2f} max/min {c[2]/c[1]:.2f} {x[2]/x[1]:.2f} C最小/D最大 {c[1]/x[2]:.2f}',flush=True)
