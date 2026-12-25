"""本物の語の最小の和と、語をなぞらせない探索の比べ。
 python wordmin.py min            … pool.txt から (前提, Q, 順) ごとの最小の和と語を wordmin.txt に書く（払いは論文 §2 の定義から。guide.h とは別に書いた）
 python wordmin.py run <前提> <和の上限> <秒> … K = 和+1 で探索。道が残らなければ切りすぎ"""
import sys, subprocess, collections, os
CASE={'B1':(-5,(0,1),()),'a9':(-5,(-2,0,1),(-1,)),'f':(-5,(-2,-1,0,1),()),'b10':(-7,(-3,0,1),(-1,-2)),'q11':(-6,(-2,0,1),(-1,)),'C':(-5,(0,1,2),())}
def charges(w):
    u=[0]
    for z in w: u.append(u[-1]+(1 if z=='+' else -1))
    n=len(w); A=[0]*n; B=[0]*n; last={}; pos=collections.defaultdict(list); P=[0]
    for x in u: P.append(P[-1]+x)
    downs=collections.defaultdict(list)
    for t in range(n):
        q=u[t]
        if w[t]=='+':
            # s: u_s=q-1, sum_{s<=i<t}(u_i-(q-1)) = -1。最も早いもの
            tgt=P[t]-(q-1)*t+1
            wit=[s for s in pos[q-1] if P[s]-(q-1)*s==tgt]
            if wit:
                if downs[q+1]: A[downs[q+1][-1]]+=1
                else: B[next(i for i in downs[q-1] if i>=wit[0])]+=1
        else: downs[q].append(t)
        pos[q].append(t)
    return u,A,B
if sys.argv[1]=='min':
    best={}
    for line in open('pool.txt'):
        w=line.strip()
        if len(w)<12: continue
        u,A,B=charges(w); c=collections.Counter(); d={}; T1=set(); T2=set()
        for t in range(len(w)):
            if w[t]=='-':
                k=A[t]+B[t]; c[u[t]]+={0:4,1:1,2:0}[k]
                if k==2: d[u[t]]=t; (T1 if t+1<len(w) and w[t+1]=='+' else T2).add(u[t])
        for name,(LO,R,F) in CASE.items():
            y=max(R)
            for x in T1:
                if all(x+r in T1 for r in R) and not any(x+f in T1 for f in F):
                    s=sum(c[h]-2*(h-1 in T2) for h in range(x+LO,x+y)); Q=','.join(str(h) for h in range(LO-1,y-1) if x+h in T2) or '-'
                    k=(name,Q,1 if d[x+y-1]<d[x+y] else 2)
                    if k not in best or s<best[k][0]: best[k]=(s,x,w)
    with open('wordmin.txt','w') as f:
        for k,v in sorted(best.items(),key=lambda z:(z[0][0],z[1][0])): print(*k,*v,file=f)
    for n in CASE: print(n,[(k[1],k[2],v[0]) for k,v in sorted(best.items(),key=lambda z:z[1][0]) if k[0]==n][:9])
else:
    name,top,lim=sys.argv[2],int(sys.argv[3]),sys.argv[4]; LO,R,F=CASE[name]; bad=n=0
    for line in open('wordmin.txt'):
        a=line.split()
        if a[0]!=name or int(a[3])>top: continue
        p=subprocess.run(['./ws_v4',str(LO),','.join(map(str,R)),','.join(map(str,F)) or '-',a[1],a[2],str(int(a[3])+1),'bits=24','limit='+lim],capture_output=True,text=True).stdout
        n+=1; r='道なし=切りすぎ' if '以上' in p else (p.split('値=')[1].split()[0] if '値=' in p else '時間切れ'); bad+='以上' in p
        print(name,'Q=',a[1],'順',a[2],'語の最小',a[3],'探索の最小',r,flush=True)
    print('組',n,'切りすぎ',bad,flush=True)
