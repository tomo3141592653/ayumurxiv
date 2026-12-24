import re
import os; H=os.path.dirname(os.path.abspath(__file__)); I=H+'/indep1.out'
D=H+'/back1_X_noS.out'
R=H+'/../../back/b1_8v6.out'
nq=lambda s: tuple(sorted(int(x) for x in s.split(',') if x not in('','-')))
ind={}
for l in open(I):
    m=re.match(r'([XMR]) K=(\d+) Q=\{(.*?)\} S=(\d) s=(\S+) surv=(\S+)',l)
    if m: ind[m[1],int(m[2]),nq(m[3]),int(m[4])]=(m[6]!='0',m[5])
mine={};cur=None
for l in open(D):
    if l[0]=='@': _,k,q=l.split(); cur=('X',int(k),nq(q),0)
    elif '生き残りあり' in l: mine[cur]=True
    elif re.search(r'生き残り 0 ',l) and l.startswith('X K='): mine.setdefault(cur,False)
ms={}
for l in open(R):
    m=re.match(r'([XMR]) K=8 Q=(\S+)',l)
    if not m: continue
    k=(m[1],8,nq(m[2]),1)
    if '生き残りあり' in l: mine[k]=True
    elif '生き残り 0 ' in l:
        mine.setdefault(k,False); s=re.search(r' s=(\d+)',l); ms[k]=s[1] if s else None
from collections import Counter
c=Counter();bad=[]
for k in sorted(set(ind)|set(mine)):
    g=(k[0],k[1],'S%d'%k[3])
    if k not in ind or k not in mine: c[g+('片方だけ',)]+=1; bad.append((k,ind.get(k),mine.get(k)))
    elif ind[k][0]==mine[k]: c[g+('一致:'+('残る' if mine[k] else '0'),)]+=1
    else: c[g+('食い違い',)]+=1; bad.append((k,ind[k],mine[k]))
for g,n in sorted(c.items()): print(g,n)
print('食い違い・欠け',len(bad)); [print(b) for b in bad[:40]]
print('s の違い',[(k,ind[k][1],ms[k]) for k in ms if k[0]=='M' and k in ind and ind[k][1].replace('-','0')!=ms[k]])
