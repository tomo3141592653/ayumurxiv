"""x−6 の窓の検査（proof.md §4）が使う事実を、本物の語で直接確かめる。
q ∈ T_2、D_2(q+1) = 1、c′(q+1) = (f_{q+2} より後の q+1 からの下りの数) + 3 D_0(q+1) の q について、
f_{q+2} より前の q+1 からの下りは 3 本以下で、その下の束は 1 時刻だけか、(j, b) = (2, 4) が高々1つ。
使い方: python3 check_window.py 最大語数 乱数の種 語のファイル…"""
import sys, re, random
from collections import Counter
from guide import charges
ws=set()
for f in sys.argv[3:]:
    for m in re.finditer(r'(?<![+\-])[+\-]{12,900}(?![+\-])', open(f,errors='ignore').read()): ws.add(m.group(0))
ws=sorted(ws); random.Random(int(sys.argv[2])).shuffle(ws)
tight=bad=nq=0; C=Counter()
for w in ws[:int(sys.argv[1])]:
    h=m=0
    for c in w: h+=1 if c=='+' else -1; m=max(m,h)
    w+='+'*(m-h+12); u,k=charges(w); f={}
    for i,a in enumerate(u): f.setdefault(a,i)
    for i in range(len(w)-1):
        if not(k[i]=='d' and w[i+1]=='-'): continue
        q=u[i]; nq+=1; L=q+1; F=f[q+2]
        dn=[t for t in range(len(w)) if u[t]==L and w[t]=='-']
        c=sum({'u':4,'a':1,'b':1,'d':0}[k[t]] for t in dn); D0=sum(k[t]=='u' for t in dn); D2=sum(k[t]=='d' for t in dn)
        p=sum(t>F for t in dn)+3*D0
        if D2!=1 or c-2!=p: continue
        tight+=1; pre=[t for t in dn if t<F]; bl=[]
        for t in pre:
            s=t+1; j=b=0
            while u[s]<L: 
                if s>t+1: j+=(u[s]==q and 1 or 0)
                b+=(q-u[s]); s+=1
            n=s-t-1; bl.append(((n-1)//2,b))
        key=tuple(sorted(bl)); C[key]+=1
        if len(pre)>3 or sum(x!=(0,0) for x in bl)>1 or any(x not in((0,0),(2,4)) for x in bl): bad+=1; print("破れ",q,bl,w)
print("語",min(len(ws),int(sys.argv[1])),"T_2 の q",nq,"当てはまる q",tight,"破れ",bad,dict(C))
