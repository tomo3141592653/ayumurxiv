"""死角を狙った語を作る。M: d_y+2 のあとに x+1 からの谷を挿し、釣り合いの up-dip を足す。R: d_y+2 と d_x の間に谷を挿す。
標準入力: guide1.py の出力（x 語 払い）、標準出力: 候補の語"""
import sys,random
rg=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
def exc(d): # 深さ d 以下の谷（文字）
    w='-';h=-1
    while h<0:
        if h>-d and rg.random()<.45: w+='-';h-=1
        else: w+='+';h+=1
    return w
rows=[l.split() for l in sys.stdin]; M=[];R=[]
for x,w,k in rows:
    x=int(x); u=[0]
    for c in w:u.append(u[-1]+(1 if c=='+' else -1))
    d={u[i]:i for i in range(len(w)) if k[i]=='d' and w[i+1]=='+'}
    dx,dy=d[x],d[x+1]
    if dy<dx: R.append((x,w,u,dx,dy))
    elif u.index(x+2)>dy: M.append((x,w,u,dx,dy))
print(len(M),len(R),file=sys.stderr)
for _ in range(N):
    if rg.random()<.5 and M:
        x,w,u,dx,dy=rg.choice(M); e=''.join(exc(rg.randint(1,7)) for _ in range(rg.randint(1,2)))
        h=0;p=A=0;s1=0
        for c in e:
            p+=h==0;A+=max(0,-1-h);s1+=h;h+=1 if c=='+' else -1
        if A>p: e+='-+'*(A-p); s1-=A-p
        f=u.index(x+2); i=dy+2
        w2=w[:i]+e+w[i:f]+'-+'*0+w[f:]
        # f_{x+2} の後の x+2 の時刻に (x+2→x+1→x+2) を足し、y の窓を釣り合わせる
        j=f+len(e); w2=w2[:j]+'-+'*max(0,-s1+rg.choice([0,0,0,-1,1]))+w2[j:]
        print(w2)
    elif R:
        x,w,u,dx,dy=rg.choice(R); T=[t for t in range(dy+2,dx+1) if u[t]==x or u[t]==x+1]
        if not T: continue
        w2=w
        ins=[(rg.choice(T),rg.choice([exc(rg.randint(1,5)),'-+','+-','--++','-+-+'])) for _ in range(rg.randint(1,3))]+[(rg.choice([t for t in range(len(w)) if x-2<=u[t]<=x and t<=dy]),'+-'*rg.randint(0,6))]
        for t,e in sorted(ins,reverse=True): w2=w2[:t]+e+w2[t:]
        f=w2.find('+'*13); 
        # 記録の上りの前の釣り合い: 終わりの上りの列に up-dip を足す
        g=len(w2)-len(w2.rstrip('+')); base=len(w2)-g
        a=base+rg.randint(0,min(g,8)); w2=w2[:a]+'-+'*rg.randint(0,8)+w2[a:]
        a=base+rg.randint(0,min(g,8)); w2=w2[:a]+'-+'*rg.randint(0,8)+w2[a:]
        print(w2)
