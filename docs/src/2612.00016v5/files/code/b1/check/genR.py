"""順序 R で d_y が d_x より前の束に入る語: d_y+2 と d_x の間の x の時刻に、x−2 から見た和が 0 の谷の組を挿し、y の窓は f_{x+2} の後の up-dip で釣り合わせる"""
import sys,random
rg=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
E=lambda d:'-'*d+'+'*d
sets=[[4],[6,2,2,2],[6,1,1,1,1],[5,5,1,1,2],[4,4],[5,'--+-+++---++'[:0] or 4]]
def val(e,L):
    h=0;s=0
    for c in e: s+=h-L; h+=1 if c=='+' else -1
    return s
def rexc(d):
    w='-';h=-1
    while h<0:
        if h>-d and rg.random()<.5: w+='-';h-=1
        else: w+='+';h+=1
    return w
rows=[]
for l in sys.stdin:
    x,w,k=l.split(); x=int(x); u=[0]
    for c in w:u.append(u[-1]+(1 if c=='+' else -1))
    d={u[i]:i for i in range(len(w)) if k[i]=='d' and w[i+1]=='+'}
    if d[x+1]<d[x]: rows.append((x,w,u,d[x],d[x+1]))
for _ in range(N):
    x,w,u,dx,dy=rg.choice(rows)
    while True:
        es=[rexc(rg.randint(1,7)) for _ in range(rg.randint(1,4))]
        s=sum(val(e,-2) for e in es)
        if s==0: break
    T=[t for t in range(dy+3,dx+1) if u[t]==x]; f=u.index(x+2)
    c=-sum(val(e,1) for e in es)
    w2=w[:f]+'-+'*c+w[f:]
    for t,e in sorted(((rg.choice(T) if rg.random()<.4 else dx,e) for e in es),reverse=True): w2=w2[:t]+e+w2[t:]
    print(w2)
