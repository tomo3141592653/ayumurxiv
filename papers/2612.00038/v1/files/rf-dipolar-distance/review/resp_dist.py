"""収率の応答（コヒーレンス込み）と n=0,1,2 の重みが、距離と向きでどう変わるか。使い方: resp_dist.py r|ori F T nat|lab Δ k(1/µs) [本数]; # no-test"""
import sys; from resp import *
md,a,b,lab,d,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=='lab',float(sys.argv[5]),float(sys.argv[6]); B=field(); Rr=rotation_CtoD()[0][1]; A=nuclei('fad',a,lab)
nC,nD=(np.linalg.eigh(x)[1][:,0] for x in (DC,DD)); TS=dict(C=nuclei('trp',b,lab),D=nuclei('trp',b,lab,rot=Rr))
def go(T,D):
    e=max(span(A,B),span(T,B)); w,P,R=setup(A,T,D,B); N=len(w); f=w[:,None]-w[None,:]; v=sum(np.abs(r)**2 for r in R[:2])/2; p=np.real(np.diag(P)); dp=np.abs(p[:,None]-p[None,:]); o=[]
    W=(f>e+d)&(f<=e+d+10); I=(f>20)&(f<=e-10)
    for n in (0,1,2): x=v*dp**n; o+= [x[W].sum()/N, x[I].sum()/N/(e-30)*10]
    om,L=lines(w,P,R[:2],k,'full'); o+=[-band_avg(om,L,k,e+d,e+d+10),-band_avg(om,L,k,20,e-10)]; return np.array(o)
if md=='r':
    rs=(1.5,1.6,1.759,1.9,2.125,2.4,2.8,3.4)
    for nm,n in (('C',nC),('D',nD)):
        X=np.array([go(TS[nm],point_dipole(r,n)) for r in rs]); s=lambda y:np.round(-np.diff(np.log(y))/np.diff(np.log(rs)),1)
        print(f'FAD{a}·Trp{b} {sys.argv[4]} {nm} の向き Δ={d:.0f} k={k:g}/µs  r=',rs)
        for i,l in enumerate(('n=0','n=1','n=2','収率応答')): print(f'  {l}: 窓',' '.join('%.2e'%x for x in X[:,2*i]),'局所指数',s(X[:,2*i]),'| 窓/内 指数',s(X[:,2*i]/X[:,2*i+1]),flush=True)
else:
    m=int(sys.argv[7]) if len(sys.argv)>7 else 60; ns=np.random.default_rng(7).normal(size=(m,3)); o={}
    for nm,r in (('C',1.7594),('D',2.1251)): o[nm]=np.array([go(TS[nm],point_dipole(r,n)) for n in ns])
    print(f'FAD{a}·Trp{b} {sys.argv[4]} Δ={d:.0f} k={k:g}/µs 向き {m} 本')
    for i,l in enumerate(('n=0','n=1','n=2','収率応答')):
        for g,nmz in ((lambda x:x[:,2*i],'窓'),(lambda x:x[:,2*i]/x[:,2*i+1],'窓/内')):
            c,x=g(o['C']),g(o['D']); print(f'  {l} {nmz}: C {c.min():.2e}–{c.max():.2e} (中央 {np.median(c):.2e}, 最大/最小 {c.max()/c.min():.1f}) D {x.min():.2e}–{x.max():.2e} ({np.median(x):.2e}, {x.max()/x.min():.1f}) C最小/D最大 {c.min()/x.max():.2f} C>D の組の割合 {(c[:,None]>x[None]).mean():.3f}',flush=True)
