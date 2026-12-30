"""HB1 だけを替える・残す実験と、Q の上位2本の固有ベクトルが「窒素の軸に垂直な S+ どうし」の形かを調べる。# no-test"""
from aniso import *
f,t=order('fad')[:4],order('trp')[:3]
mix=lambda w,names,ms:[x for n,m in zip(names,ms) for x in nuc(w,[n],m)]
for lA in ('nat','lab'):
    for ms in (('nat','nat','nat'),('nat','lab','nat'),('nat','nat','lab'),('nat','lab','lab'),('lab','lab','lab'),('lab','nat','lab'),('lab','lab','nat')):
        rep(f'FAD4:{lA} Trp[NE1:{ms[0]} HB1:{ms[1]} HE1:{ms[2]}]',nuc('fad',f,lA),mix('trp',t,ms))
A,T=nuc('fad',f,'lab'),nuc('trp',t,'lab')
for nm,A,T,lo in (('lab',A,T,75.),('nat',nuc('fad',f,'nat'),nuc('trp',t,'nat'),span(nuc('fad',f,'nat'),B)+12)):
    q=Qfast(A,T,B,lo,lo+10)[0]; w,U=np.linalg.eigh(q); top=U[:,-2:]
    b=np.linalg.eigh(nuc('trp',['NE1'],'nat')[0][0])[1]; b=b[:,np.argmax(np.abs(np.linalg.eigvalsh(nuc('trp',['NE1'],'nat')[0][0])))]; a=np.array([0,0,1.])
    def pl(n): x=np.cross(n,[1,0,0]); x/=np.linalg.norm(x); return x+1j*np.cross(n,x)
    for l,v in (('S+S+',np.kron(pl(a),pl(b))),('S+S-',np.kron(pl(a),pl(b).conj()))):
        Z=np.linalg.qr(np.c_[v.real,v.imag])[0]; print(nm,'NE1 の軸',b.round(2),l,'上位2本との重なり',np.round(np.linalg.svd(Z.T@top)[1]**2,2),' この面の Q の跡の割合 %.2f'%(np.trace(Z.T@q@Z)/np.trace(q)))
    v=spread(q,1.7594); print('  最小の向き',ns[v.argmin()].round(2),'最大の向き',ns[v.argmax()].round(2),' 結晶の向き C',np.linalg.eigh(DC)[1][:,0].round(2),'D',np.linalg.eigh(DD)[1][:,0].round(2))
