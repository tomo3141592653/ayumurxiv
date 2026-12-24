"""(S)（REQ=0）で、本物の語の Q ごとの最小値 と hs の下限 を比べる。下限 > 語の最小 なら誤り。"""
import subprocess,collections
best={}
for line in open('g0.txt'):
    x,w,k=line.split(); x=int(x); u=[0]
    for c in w: u.append(u[-1]+(1 if c=='+' else -1))
    d={u[i]:i for i in range(len(w)) if k[i]=='d'}; T2={h for h,i in d.items() if w[i+1]=='-'}
    dx=d[x]
    Q=tuple(sorted(h-x for h in T2 if x-6<=h<x and not(h==x-1 and d[h]>dx)))
    s=sum({'u':4,'a':1,'b':1,'d':0}[k[i]] for i in range(dx) if w[i]=='-' and x-5<=u[i]<x)-2*sum(q in Q for q in range(-6,-1))
    if s<best.get(Q,99): best[Q]=s
bad=0
for Q,s in sorted(best.items(),key=lambda t:t[1]):
    q=",".join(map(str,Q)) or "-"; kk=min(s+1,8)
    r=subprocess.run(['timeout','15','./hs','0','-',str(kk),q,'1','0.1','3'],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    v=r.split('下限 ')[1].split(' 節点')[0] if '下限 ' in r else '時間切れ'; n=int(v.split('（')[0].split(' ')[0]) if '下限 ' in r else -1; f='' if n<=s else ' 誤り'; bad+=n>s; print(flush=True,*(q,'語',s,'探索',v,f))
print('誤り',bad)
