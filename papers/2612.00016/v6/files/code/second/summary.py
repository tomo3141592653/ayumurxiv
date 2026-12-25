"""出力をそろえて数える: 全部の (Q, 順) があるか、版が 1 つか、引数と K が合っているか、全部「以上」か。
 python summary.py a9 9 [compare]   compare を付けると元の出力（結論だけ）と組ごとに比べる"""
import sys, re, itertools, os, glob, collections
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
CASE={'a9':(-5,'-2,0,1','-1'),'f':(-5,'-2,-1,0,1','-'),'b10':(-7,'-3,0,1','-1,-2'),'q11':(-6,'-2,0,1','-1'),'C':(-5,'0,1,2','-')}
OLD={('a9',9):'last2/back/a9_k9',('b10',10):'last2/back/b10_k10',('q11',11):'last2/back/q11_k11',('f',12):'c/back/f12h',('C',14):'c/back/all14h'}
name=sys.argv[1]; K=int(sys.argv[2]); LO,REQ,FORB=CASE[name]; req=[int(x) for x in REQ.split(',')]
H=[h for h in range(LO-1,max(req)-1) if h not in req]
want=[(c,o) for r in range(len(H)+1) for c in itertools.combinations(H,r) for o in (1,2)]
vers=set(); miss=[]; bad=[]; surv=[]; nodes=secs=0; big=[]; drop=collections.Counter(); evict=0; done=set()
pat=re.compile(r'LO=(\S+) REQ=(\S+) FORB=(\S+) Q=(\S+) 順(\d) (下限 (\d+) 以上|続け方あり 値=(\d+)) 節点 (\d+).*外した 請求(\d+) 式(\d+) 候補(\d+) 代入(\d+) 上書き (\d+) (\d+)秒')
for c,o in want:
    q=','.join(map(str,c)) or '-'; f=f'{D}/out/{name}_k{K}/Q{q}_o{o}.txt'
    if not os.path.exists(f): miss.append((q,o)); continue
    s=open(f).read(); m=pat.search(s)
    if not m: bad.append((q,o,s.strip()[-80:])); continue
    if (int(m[1]),m[2],m[3],m[4],int(m[5]))!=(LO,REQ,FORB,q,o): bad.append((q,o,'引数違い')); continue
    vers.add(s.split('\n')[0]); n=int(m[9]); nodes+=n; secs+=int(m[15]); big.append((n,q,o,int(m[15]))); evict+=int(m[14])
    for i,k in zip((10,11,12,13),('請求','式','候補','代入')): drop[k]+=int(m[i])
    if m[7]: 
        (done.add((q,o)) if int(m[7])==K else bad.append((q,o,'K 違い')))
    else: surv.append((q,o,int(m[8])))
print(f'({name}) K={K}: 「{K} 以上」{len(done)}/{len(want)}、続け方あり {len(surv)}、無い {len(miss)}、ほかの問題 {len(bad)}、節点 {nodes:,}、時間の和 {secs} 秒、外した {dict(drop)}、上書き {evict:,}')
for x in surv: print('  続け方あり Q={%s} 順%d 値 %d'%x)
for x in bad[:10]: print('  問題',x)
if miss and len(miss)<len(want): print('  無い組（先頭）',miss[:6])
for n,q,o,t in sorted(big,reverse=True)[:3]: print(f'  大きい順: Q={{{q}}} 順{o} 節点 {n:,} {t}秒')
print('  版:',vers)
if 'compare' in sys.argv and (name,K) in OLD:
    ok=diff=no=0; cutoff=[]
    for c,o in want:
        q=','.join(map(str,c)) or '-'; f=f'{R}/{OLD[(name,K)]}/Q{q}_o{o}.txt'
        if not os.path.exists(f): no+=1; continue
        t=open(f).read(); a=f'下限 {K} 以上' in t
        if not a and '続け方あり' not in t:   # 元はこの組を時間で打ち切り、場合分け（split14h・split14hb）で示した
            if (q,o) in done: cutoff.append(f'{{{q}}} 順{o}')
            continue
        if (q,o) in done or any(x[:2]==(q,o) for x in surv):
            if a==((q,o) in done): ok+=1
            else: diff+=1; print('  結論が違う',q,o,'元',a)
    print(f'  元との比べ: 同じ {ok}、違う {diff}、元のファイル無し {no}、元は打ち切って場合分け・こちらは分けずに「以上」 {cutoff}')
