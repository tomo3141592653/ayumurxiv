"""手元の語から (C) の場合（Q = T_2 ∩ [x−6, x+1] − x、順、x−1 ∈ T_1 か）ごとの最小の語を取り、min_words.txt と表を出す。払いは定義から（b2/back/guide.py）。"""
import sys,re,glob,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../b2/back'))
from guide import charges
W={}
for e in('txt','out'):
    for f in glob.glob(os.path.join(H,'..','**','*.'+e),recursive=True):
        if os.path.normpath(f).startswith(H+os.sep): continue
        for m in re.finditer(r'(?<![+\-])[+\-]{12,900}(?![+\-])',open(f,errors='ignore').read()): W[m.group(0)]=1
for f in sys.argv[1:]:
    for m in re.finditer(r'(?<![+\-])[+\-]{12,900}(?![+\-])',open(f,errors='ignore').read()): W[m.group(0)]=1
best={}; n=0
for w0 in W:
    h=m=0
    for c in w0: h+=1 if c=='+' else -1; m=max(m,h)
    w=w0+'+'*(m-h+12); u,k=charges(w)
    d={u[i]:i for i in range(len(w)) if k[i]=='d'}; T1={h for h,i in d.items() if w[i+1]=='+'}; T2=set(d)-T1
    for x in T1:
        if x+1 in T1 and x+2 in T1:
            n+=1; s=sum({'u':4,'a':1,'b':1,'d':0}[k[i]] for i in range(len(w)) if w[i]=='-' and x-5<=u[i]<=x+1)-2*sum(q in T2 for q in range(x-6,x+1))
            key=(tuple(sorted(q-x for q in T2 if x-6<=q<=x+1)),1 if d[x+1]<d[x+2] else 2,x-1 in T1)
            if key not in best or s<best[key][0]: best[key]=(s,x,w0)
print('語',len(W),'組',n)
with open(os.path.join(H,'min_words.txt'),'w') as g:
    for key,(s,x,w) in sorted(best.items(),key=lambda t:t[1][0]):
        print(s,'Q=',list(key[0]),'順',key[1],'x−1∈T1' if key[2] else ''); print(s,key,x,w,file=g)
