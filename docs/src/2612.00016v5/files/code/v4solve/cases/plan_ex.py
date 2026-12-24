"""run_all.sh の段取り（環境変数 K, out）。1: X の残り、2: s_Q を測る Q、3: M・R の残り（M は s_Q つき）、4: 集計（全部の Q が、X の 0 か、M と R の両方の 0 で済んでいるか）"""
import sys,re,os
from itertools import combinations
ph=sys.argv[1]; K=int(os.environ["K"]); L=open(os.environ["out"]).read().splitlines()
Qs=[",".join(map(str,c)) or "-" for r in range(7) for c in combinations(range(-6,0),r) if int(os.environ['EX']) not in c]
r={}; s={}; sd=set(); used={}
for l in L:
    m=re.match(r"([MRXs]) K=(\d+) Q=(\S+) (.*)$",l)
    if not m: continue
    a,k,q,rest=m[1],int(m[2]),m[3],m[4]; z=re.search(r"生き残り (\d+) ",rest); n=int(z[1]) if z else 1
    if a=="s":
        sd.add(q)
        if n==0: assert "(S)=0" in rest; s[q]=max(s.get(q,0),k)
    elif k==K:
        r[a,q]=n; u=re.search(r"s=(\d+)",rest)
        if a=="M" and u: used[q]=int(u[1])
MR=lambda q:r.get(("M",q))==0 and r.get(("R",q))==0
left=[q for q in Qs if r.get(("X",q),0 if ph!="1" else 1)!=0 and not MR(q)]
if ph=="1": print("\n".join(q for q in Qs if ("X",q) not in r and not MR(q)))
elif ph=="2": print("\n".join(q for q in left if "-1" not in q.split(",") and q not in sd and ("M",q) not in r))
elif ph=="3":
    for q in left:
        for m in "RM":
            if (m,q) not in r: print(m,q,s.get(q,0) if m=="M" else 0)
else:
    x=[q for q in Qs if r.get(("X",q))==0]; b=[q for q in Qs if q not in x and MR(q)]; rest=[q for q in Qs if q not in x and q not in b]
    bad=[q for q,u in used.items() if u>s.get(q,0)]
    print("集計: Q %d 通り"%len(Qs),"、X で済み",len(x),"M・R で済み",len(b),"残り",len(rest),rest[:10],"M・R で生き残りのあるもの",[k+(v,) for k,v in r.items() if v and k[0]!="X"],"根拠の無い s を使ったもの",bad)
