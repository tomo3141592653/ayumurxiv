"""向きの依存の原因を調べる。(1) S_A・S_B の成分の異方性: 帯に寄与する遷移の Gram (2) Q の固有値 (3) 入れ替えの実験:
標識の片方だけ・水素を外す・超微細を等方にする・帯の位置を ν_A+ν_B から測る。使い方: aniso.py; # no-test"""
import sys; from fastq import *
B=field(); R=rotation_CtoD()[0][1]; iso=lambda n:[(np.eye(3)*np.sqrt(np.sum(T*T)/3),I) for T,I in n]
def nuc(w,names,mode):
    """mode: nat / lab / N（窒素だけ標識）/ H（水素だけ標識）"""
    o=[]; el={n:v['element'] for n,v in json.load(open(f'{HERE}/leb23_{w}.json'))['data'].items()}
    for n in names: o+=nuclei(w,[n],{'nat':False,'lab':True,'N':el[n]=='14N','H':el[n]=='1H'}[mode])
    return o
def comp(A,T,lo,hi):
    """帯に入る組で、A の |S^i|²（B の |S|² を掛けて足す）の比 x:y:z と、主軸での最小/最大。先頭の近似の重み 1/Ω² は無視"""
    o=[]
    e=[pt2.eig(n,B) for n in (A,T)]
    for (E,S),(E2,S2) in ((e[0],e[1]),(e[1],e[0])):
        d2=(E2[:,None]-E2[None,:]).ravel(); s2=(np.abs(S2)**2).sum(0).ravel(); k=np.argsort(d2); c=np.r_[0,np.cumsum(s2[k])]; d=E[:,None]-E[None,:]
        w=c[np.searchsorted(d2[k],hi-d)]-c[np.searchsorted(d2[k],lo-d)]; G=np.einsum('iab,jab,ab->ij',S.conj(),S,w).real; o.append(np.linalg.eigh(G/np.trace(G)))
    return o
def rep(l,A,T,d=12,far=None):
    e=max(span(A,B),span(T,B)); tot=span(A,B)+span(T,B); lo=e+d if far is None else e+far*(tot-e); hi=lo+10
    q,x,y,N=Qfast(A,T,B,lo,hi); v=spread(q,1.7594); ev,U=np.linalg.eigh(q); ev=ev[::-1]; g=comp(A,T,lo,hi)
    print(f'{l}: 幅 {x:.1f}/{y:.1f} 帯 {lo:.0f}–{hi:.0f} 位置(帯の中央−端)/(和−端) {(lo+5-e)/(tot-e):.2f} max/min {v.max()/v.min():.2f} (5–95% {np.quantile(v,.95)/np.quantile(v,.05):.2f}) 平均 {v.mean():.2e} | S_A 主値 {np.round(g[0][0],2)} 最小の軸 {np.round(g[0][1][:,0],2)} | S_B {np.round(g[1][0],2)} 最小の軸 {np.round(g[1][1][:,0],2)} | Q の固有値/和 {np.round(ev[:5]/ev.sum(),2)}',flush=True); return q
if __name__=='__main__':
    f,t=order('fad')[:4],order('trp')[:3]; t4=order('trp')[:4]
    print('核',f,t4)
    for mA in ('nat','N','H','lab'):
        for mB in ('nat','N','H','lab'):
            rep(f'FAD4:{mA} Trp3:{mB}',nuc('fad',f,mA),nuc('trp',t,mB))
    print('--- 帯の位置を (端→幅の和) の割合でそろえる')
    for m in ('nat','lab'):
        for far in (.15,.3,.5,.7): rep(f'FAD4·Trp3 {m} 割合{far}',nuc('fad',f,m),nuc('trp',t,m),far=far)
    print('--- 等方化（ノルムはそのまま）')
    for m in ('nat','lab'):
        a,b=nuc('fad',f,m),nuc('trp',t,m); rep(f'{m} FAD 等方',iso(a),b); rep(f'{m} Trp 等方',a,iso(b)); rep(f'{m} 両方等方',iso(a),iso(b))
    print('--- 水素を外す')
    H=[n for n in f if n[0]=='H']; rep('nat FAD[N5,N10]·Trp3',nuc('fad',['N5','N10'],'nat'),nuc('trp',t,'nat')); rep('lab FAD[N5,N10]·Trp3',nuc('fad',['N5','N10'],'lab'),nuc('trp',t,'lab'))
    rep('nat FAD4·Trp[NE1]',nuc('fad',f,'nat'),nuc('trp',['NE1'],'nat')); rep('lab FAD4·Trp[NE1]',nuc('fad',f,'lab'),nuc('trp',['NE1'],'lab'))
