"""生き残りの一覧（surv.txt の形）から、変数に小さい値を入れて本物の語を作り、定義どおりに払いと Σc′ を計算する。
出力: 本物の組 "g x 語 払い"（guide の入力）を標準出力、集計を標準エラーに。"""
import sys,re,itertools
from collections import Counter
sys.path.insert(0,'../back'); from guide import charges
def deep(LO,j,b):
    # 高さ LO-1 から始まり終わる 2j+1 個、Σ(LO-1-u)=b。
    if (b-j)%2 or b<j or b>j*j: return None
    d=[0]+[1 if i%2 else 0 for i in range(1,2*j)]+[0] if j else [0]
    ex=(b-j)//2
    while ex:
        for i in range(1,2*j):
            if d[i]<d[i-1] and d[i]<d[i+1]: d[i]+=2; ex-=1; break
            if ex and i in(1,) and False: pass
        else: return None
    return [LO-1-x for x in d]
def high(Y,a,bp):
    if bp and not a: return None
    h=[Y-1]
    for i in range(a): h+=[Y]+([Y+1,Y]*bp if i==0 else [])+[Y-1]
    return h
def solve(rng,eqs,lim=9):
    n=len(rng); 
    def ok(v): return all(e[0]+sum(k*v[i] for i,k in e[1])==0 for e in eqs)
    R=[range(l,(min(u,l+lim) if u>=0 else l+lim)+1) for l,u in rng]
    # 式に出る変数だけ総当たり、残りは下限
    used=sorted({i for e in eqs for i,_ in e[1]}); base=[l for l,_ in rng]; cnt=0
    for t,c in enumerate(itertools.product(*[R[i] for i in used])):
        if t>30000: return
        v=base[:]
        for i,x in zip(used,c): v[i]=x
        if ok(v):
            yield v; cnt+=1
            if cnt>=12: return
def words(g,l):
    LO=-5;Y=g; body,rest=l.split(' |',1); tr=body.split(' ',2)[2]
    parts=rest.split(' | '); rng=[(int(a),int(b)) for a,b in re.findall(r'z\d+∈\[(-?\d+),(-?\d+)\]',parts[0])]
    eqs=[]
    for p in parts[1:]:
        p=p.strip()[:-2]; m=re.match(r'-?\d+',p); eqs.append((int(m.group(0)),[(int(i),int(k)) for k,i in re.findall(r'([+-]\d+)z(\d+)',p)]))
    toks=tr.replace('[~] ','[~]').replace('. ','.').split()
    base=list(solve(rng,eqs))
    # 自由な変数も少し振る
    more=[]
    for v in base[:4]:
        for i in range(len(v)):
            w=v[:]; w[i]+=2
            if (rng[i][1]<0 or w[i]<=rng[i][1]) and all(e[0]+sum(k*w[q] for q,k in e[1])==0 for e in eqs): more.append(w)
    for v in base+more:
        it=iter(v); h=high(Y,next(it),next(it))
        if h is None: continue
        seq=[Y]+h; ok=True
        for tk in toks[1:]:
            if tk[0]=='[': j=next(it);B=next(it); d=deep(LO,j,j+B); 
            elif tk[0]=='.': d=[LO-1]
            elif tk[0]=='^': d=high(Y,next(it),next(it)); 
            else: d=[int(re.match(r'-?\d+',tk).group(0))]
            if d is None: ok=False;break
            seq+=d
            if tk[0] in '[.': seq.append(LO)
        if not ok: continue
        s=seq[::-1]; assert all(abs(a-b)==1 for a,b in zip(s,s[1:])),(tr,s)
        w=''.join('+' if b>a else '-' for a,b in zip(s,s[1:]))+'-'+'+'*16; yield w,s[0]
def analyse(w):
    u,k=charges(w); T1=set();T2=set();c=Counter()
    for i,ch in enumerate(w):
        if ch=='-': c[u[i]]+={'u':4,'a':1,'b':1,'d':0}[k[i]]
        if k[i]=='d': (T1 if w[i+1]=='+' else T2).add(u[i])
    return u,k,T1,T2,c
def pairs(w):
    u,k,T1,T2,c=analyse(w)
    for x in T1:
        for g in (0,2,3,4):
            if x+g in T1 and not any(x+j in T1 for j in range(1,g)):
                yield g,x,k,sum(c[h]-2*(h-1 in T2) for h in range(x-5,x+g)),(g>0 and x-1 in T1),tuple(sorted(q-x for q in T2 if x-6<=q<x+g))
if __name__=='__main__':
    n=Counter(); mn={}; seen=set()
    for line in open(sys.argv[1]):
        tag,g,K,q,l=line.rstrip('\n').split(' ',4); g=int(g);K=int(K); n[tag,g,K]+=1; hit=False;any_=False
        for w,s0 in words(g,l):
            any_=True
            if w in seen: continue
            seen.add(w)
            for G,x,k,s,l1,Q in pairs(w):
                if G==g and x==-s0:
                    n[tag,g,K,'組あり']+=1
                    if s<K and ','.join(map(str,Q))==('' if q=='-' else q): 
                        hit=True
                        if tag=='OLDONLY': sys.stderr.write(f'!!! 本物 {g} {K} {q} {s} {w}\n')
                    mn[tag,g,q]=min(mn.get((tag,g,q),99),s)
                if not l1: print(G,x,w,k)
        n[tag,g,K,'語にできた']+=any_; n[tag,g,K,'本物で値<K']+=hit
    for a in sorted(n.items(),key=str): print(*a,file=sys.stderr)
    print(mn,file=sys.stderr)
