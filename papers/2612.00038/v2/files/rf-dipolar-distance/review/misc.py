"""本文の照合で足りない数字: check_pt2 の比、J=±2、Δ=12 の exact、PT/exact の Δ=12 と内側。# no-test"""
import sys; sys.path.insert(0,'..'); from core import *; import pt2
B=field(); R=rotation_CtoD(); print('回転の残差',[round(r[0],8) for r in R]); R=R[0][1]
print('固有値',np.linalg.eigvalsh(DC),np.linalg.eigvalsh(DD),'r',[(KAPPA/-np.linalg.eigvalsh(d)[0])**(1/3) for d in (DC,DD)])
A,T=nuclei('fad',3),nuclei('trp',3); p=pt2.strength(pt2.Q(A,T,B)[0],DC)
for s in (.03,.25,.5,1): print('標識 D×',s,'%.4f'%(band(*spectrum(A,T,s*DC,B))/s/s/p))
s0=band(*spectrum(A,T,DC,B))
for J in (-2,2): print('J',J,'比 %.3f'%(band(*spectrum(A,T,DC-2*J*np.eye(3),B))/s0))
o=[]
for rot,D in ((None,DC),(R,DD)):
    A,T=nuclei('fad',4,False),nuclei('trp',3,False,rot=rot); e=max(span(A,B),span(T,B)); fq,it,N=spectrum(A,T,D,B); o.append((band(fq,it,N,e+12,e+22),pt2.strength(pt2.Q(A,T,B,e+12,e+22)[0],D),band(fq,it,N,20,e-10)/(e-30)*10))
print('天然 FAD4Trp3 Δ=12 exact',o,'C/D exact %.3f PT %.3f'%(o[0][0]/o[1][0],o[0][1]/o[1][1]),'窓/内 %.4f %.4f'%(o[0][0]/o[0][2],o[1][0]/o[1][2]))
