# 自分の数え直し: plan.py を使わない
import itertools,collections
K=8; allQ={tuple(c) for r in range(7) for c in itertools.combinations(range(-6,0),r)}
res=collections.defaultdict(list); s=collections.defaultdict(dict); other=[]
for l in open("%s/back/b1_8v6.out"%__import__('sys').argv[1]):
    p=l.split()
    if not p or p[0] not in("X","M","R","s"): 
        if not l.startswith("生き残り cost"): other.append(l.strip())
        continue
    k=int(p[1][2:]); q=() if p[2]=="Q=-" else tuple(map(int,p[2][2:].split(",")))
    if p[3]=="終わり": continue
    if p[3].startswith("生き残りあり"): (s[q] if p[0]=="s" else res[p[0],q]).__setitem__(k,1) if p[0]=="s" else res[p[0],q].append((k,1,None,None)); continue
    d={}; i=3
    assert p[3].startswith("s=") and p[4].startswith("(S)="), l
    n=int(p[p.index("生き残り")+1]); of=int(p[p.index("式あふれ")+1]); kf=int(p[-1]); assert of==0 and kf==0,l
    sq=int(p[3][2:]); S=int(p[4][4:])
    if p[0]=="s": assert S==0 and sq==0; s[q][k]=n
    else: res[p[0],q].append((k,n,sq,S))
cov={'X':0,'MR':0}; bad=[]; 
for q in sorted(allQ,key=lambda q:(len(q),q)):
    x=res.get(("X",q)); assert x and len(x)==1 and x[0][0]==K
    if x[0][1]==0: assert x[0][3]==1; cov['X']+=1; continue
    m=res.get(("M",q)); r=res.get(("R",q))
    ok=m and r and len(m)==len(r)==1 and m[0][0]==r[0][0]==K and m[0][1]==r[0][1]==0
    u=m[0][2]
    if u: ok=ok and -1 not in q and s[q].get(u)==0
    if -1 in q: ok=ok and u==0
    if ok: cov['MR']+=1; print(q,"s_Q",u,"s runs",dict(s[q]))
    else: bad.append(q)
print(len(allQ),cov,"bad",bad,"keys outside",[k for k in res if k[1] not in allQ],other)
