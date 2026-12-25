"""生き残りの道筋（back1 の出力）を実際の語にして採点する。変数は小さい解を総当たり、左端より前は x−6 以下の歩みで、請求（高さ x−6, x−7）を全部満たすものを幅優先で作る。
使い方: python realize.py 出力ファイル… → 値の小さい順"""
import sys,re,random,itertools,time
sys.path.insert(0,__file__.rsplit('/',2)[0] if '/' in __file__ else '..')
from common import pairs
def deep(j,b,rng):  # 2j+1 個、面積 b、x−5 から x−5 まで（間の時刻の高さ −6−… を返す）。無ければ None
    if j==0: return [-6]
    for _ in range(300):
        p=[0]
        while len(p)<2*j+1:
            up=rng.random()<.5 and p[-1]>0
            p.append(p[-1]-1 if up else p[-1]+1)
        if p[-1]==0 and sum(p)==b: return [-6-v for v in p]
    return None
def block(k,a,b,rng): # 高さ 0 から 0。最初の k 個は (0,1)、a 個の 0→1、b 個の 2
    if b==0: return [0]+[1,0]*a
    m=a-k; out=[0]+[1,0]*k; ds=[0]*m; ds[0]=1
    for _ in range(b-1): ds[rng.randrange(m)]+=1
    for d in ds: out+=[1]+[2,1]*d+[0]
    return out
def sols(nv,lo,hi,eqs,lim=40):
    cap=[min(h if h>=0 else l+14,l+14) for l,h in zip(lo,hi)]; out=[]
    def rec(i,v):
        if len(out)>=lim: return
        if i==nv: out.append(v[:]); return
        for z in range(lo[i],cap[i]+1):
            v.append(z)
            if all(chk(e,v) for e in eqs): rec(i+1,v)
            v.pop()
    def chk(e,v):
        c,co=e; s=c+sum(k*v[i] for i,k in co.items() if i<len(v)); a=b=s
        for i,k in co.items():
            if i>=len(v): a+=min(k*lo[i],k*cap[i]); b+=max(k*lo[i],k*cap[i])
        return a<=0<=b
    rec(0,[]); return out
DBG=0; SH=25
stat={}
memo={}
def lefts(u0,need,rng,N=140,D=9,k=3):
    """suf の左に付ける歩み（高さ ≤ −6）を幅優先で作る。need の (L,V): 高さ L の時刻 s で、s から suf の先頭までの Σ(u−L) = V になるものがある。最後の要求が満ちたところで止める。k 本まで"""
    if (u0,need) in memo: return memo[u0,need]
    full=(1<<len(need))-1; st=(u0,0,0); lay={(u0,0,0):None}; hist=[lay]; out=[]
    if full==0: return [[]]
    for n in range(1,N):
        nw={}
        for (u,s6,m) in lay:
            for v in (u+1,u-1):
                if v>-6 or v<-6-D: continue
                t6=s6+v+6; mm=m; bad=False
                for i,(L,V) in enumerate(need):
                    if mm>>i&1: continue
                    S=t6+n*(-6-L)
                    if v==L and S==V: mm|=1<<i
                    elif S<V-(3 if L==-6 else 12): bad=True;break
                    elif L==-6 and S<V: bad=True;break
                if bad: continue
                q=(v,t6,mm)
                if q not in nw: nw[q]=(u,s6,m)
        hist.append(nw); lay=nw
        for q in nw:
            if q[2]==full:
                p=[];c=q
                for i in range(n,0,-1): p.append(c[0]); c=hist[i][c]
                out.append(p)
                if len(out)>=k: break
        if len(out)>=k or not nw or len(nw)>60000: break
    memo[u0,need]=out; return out
def main():
    global DBG
    rng=random.Random(5); T0=time.time(); best={}
    lines=[l for f in sys.argv[1:] for l in open(f) if l.startswith('生き残り')]; rng.shuffle(lines)
    for l in lines:
        if time.time()-T0>70: break
        head,rest=l.split('|',1); tok=head.split()[2:]
        z=re.findall(r'z(\d+)∈\[(-?\d+),(-?\d+)\]',rest); nv=len(z); lo=[int(a[1]) for a in z]; hi=[int(a[2]) for a in z]
        eqs=[(int(re.match(r'-?\d+',e.strip()).group()),{int(i):int(k) for k,i in re.findall(r'([+-]\d+)z(\d+)',e)}) for e in rest.split('|') if '=0' in e]
        ss=sols(nv,lo,hi,eqs); rng.shuffle(ss); ss=ss[:12]
        for v in [q for q in ss[:12] for _ in range(SH)]:
            it=iter(v); R=[]; ok=True; start=tok[0][0]; first=True
            seq=[1] if start=='y' else [0]  # 後ろから
            def hb(kind,last):
                if kind=='.': a=next(it); return block(0,a,0,rng)
                if kind=='T':
                    k=next(it);p=next(it);b=next(it)+1
                    if last: # d_y の直前
                        o=block(k,k+p+1,b,rng); return o[:-1] if o[-2]==1 else o
                    return block(k,k+p+1,b,rng)
                a=next(it)+next(it); return block(0,a,0,rng)
            if start=='y':
                kind=tok[0][2]
                if kind in 'TUV':
                    k=next(it);p=next(it);b=next(it)+1; o=[0]+[1,0]*k
                    if kind=='T': o+=[1]+[2,1]*(b-1)+[2]
                    elif kind=='U': o+=[1]+[2,1]*b+[0]+[1,0]*(p-1)
                    else: o+=[1]+[2,1]*(b-1)+[0]+[1,0]*(p-1)+[1,2]
                    seq+=o[::-1]
                else: seq+=block(0,next(it),0,rng)[::-1]
            else:
                if tok[0][1]=='^': b=hb(tok[0][2],False); seq+=b[::-1][1:]
            for t in tok[1:]:
                m=re.match(r'\^([.TD])0',t)
                if m:
                    b=hb(m.group(1),False); seq+=b[::-1]
                    if 'd' in t and m.group(1)=='.' and any(e[0]==0 and len(e[1])==3 for e in eqs): next(it);next(it)
                elif t=='.': seq.append(-6)
                elif t=='[~]':
                    j=next(it);B=next(it); d=deep(j,j+2*B,rng)
                    if d is None: ok=False;break
                    seq+=d
                else: seq.append(int(re.match(r'-?\d+',t).group()))
            if not ok: continue
            suf=seq[::-1]
            if any(abs(a-b)!=1 for a,b in zip(suf,suf[1:])): print('つながらない',l[:150],suf); continue
            # 左の請求: 下り h に対する帰りの上り r、証人の高さ h−2 < −5
            ch=re.findall(r'(-?\d)([uabd])',head); 
            need=[]
            for i in range(len(suf)-1):
                if suf[i]<=-4 and suf[i]>=-5 and suf[i+1]<suf[i]:
                    r=next((q for q in range(i+1,len(suf)-1) if suf[q]==suf[i]-1 and suf[q+1]==suf[i]),None)
                    if r is None: continue
                    L=suf[i]-2; S=-1; hit=False
                    acc=0
                    for s in range(r-1,-1,-1):
                        acc+=suf[s]-L
                        if suf[s]==L and acc==-1: hit=True;break
                    if not hit: need.append((L,-(sum(suf[s]-L for s in range(r))+1)))
            for left in lefts(suf[0],tuple(sorted(set(need))),rng):
                stat['ok']=stat.get('ok',0)+1
                walk=left+suf; w='+'*2+''.join('+' if b>a else '-' for a,b in zip(walk,walk[1:]))
                # d_y の後ろ: (x, x+1) の上下 j 回。d_y の B の窓の和を −1 にするのに要る（x+1 からの下りは和に入らない）
                for w1 in ([w+'-'+'+-'*j+'++' for j in range(14)] if start=='y' else [w+'-+++']):
                    for s,Q,o,x in pairs(w1):
                        key=(tuple(sorted(Q)),o)
                        if key not in best or s<best[key][0]: best[key]=(s,x,w1)
            stat['try']=stat.get('try',0)+1
    print(stat)
    for k,v in sorted(best.items(),key=lambda t:t[1][0]): print(v[0],k[1],'Q='+','.join(map(str,k[0])),'x=%d'%v[1],v[2])
main()
