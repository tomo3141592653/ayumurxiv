"""軸対称の超微細どうしの見積もり: 振幅 ≈ D_{aβ}S_A^p S_B^β/ω_B（β⊥b）と D_{αb}/ω_A（α⊥a）。Q の上位の固有ベクトルがこの4成分に乗るか、
S(n) ∝ |(a·D)_⊥b|²/ω_B² + |(D·b)_⊥a|²/ω_A² が向きの依存を再現するか。a=FAD の N の軸 z、b=NE1 の軸。# no-test"""
from aniso import *
f,t=order('fad')[:4],order('trp')[:3]; Tn=nuc('trp',['NE1'],'nat')[0][0]; w,U=np.linalg.eigh(Tn); b=U[:,np.argmax(np.abs(w))]; a=np.array([0,0,1.])
def perp(n): x=np.cross(n,[1,0,0]); x/=np.linalg.norm(x); return x,np.cross(n,x)
print('NE1 の主値',w.round(2),'軸 b',b.round(3),'a·b',round(a@b,3))
P=KAPPA/2/1.7594**3*(np.eye(3)[None]-3*np.einsum('ki,kj->kij',ns,ns))
for nm,m,d in (('標識 Δ=12','lab',12),('標識 75–85 MHz','lab',None),('天然 Δ=12','nat',12)):
    A,T=nuc('fad',f,m),nuc('trp',t,m); e=max(span(A,B),span(T,B)); lo=75. if d is None else e+d; q=Qfast(A,T,B,lo,lo+10)[0]; ev,V=np.linalg.eigh(q); tr=ev.sum()
    Z1=np.array([np.kron(a,x) for x in perp(b)]).T; Z2=np.array([np.kron(x,b) for x in perp(a)]).T; top=V[:,-2:]; Z=np.linalg.qr(np.c_[Z1,Z2])[0]
    print(nm,'Q の跡の割合: D_a⊥b の2成分 %.2f  D_⊥a b の2成分 %.2f  残り5成分 %.2f'%(np.trace(Z1.T@q@Z1)/tr,np.trace(Z2.T@q@Z2)/tr,1-np.trace(Z.T@q@Z)/tr),' 上位2本と D_a⊥b の重なり',np.round(np.linalg.svd(Z1.T@top)[1]**2,2))
    v=spread(q,1.7594); aD=np.einsum('i,kij->kj',a,P); Db=np.einsum('kij,j->ki',P,b); x1=(aD**2).sum(1)-(aD@b)**2; x2=(Db**2).sum(1)-(Db@a)**2
    M=np.c_[x1,x2,np.full(len(v),np.sum(P[0]**2))]; c,_,_,_=np.linalg.lstsq(M,v,rcond=None); fit=M@c; print('   S(n) の当てはめ c1 c2 c0',c,' R² %.3f'%(1-((v-fit)**2).sum()/((v-v.mean())**2).sum()),' x1 だけの相関 %.3f'%np.corrcoef(x1,v)[0,1],' x1 の最小/最大/平均 %.1f %.1f %.1f'%(x1.min(),x1.max(),x1.mean()), 'max/min %.2f 当てはめ %.2f'%(v.max()/v.min(),fit.max()/fit.min()))
