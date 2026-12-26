import subprocess
src=open('gbig.cpp').read()
M=[("V0x の定数","V=add(V,n,-(Y-1)); V.c+=1; return V; }","V=add(V,n,-(Y-1)); V.c+=2; return V; }"),
("V0y の定数","E V=add(S.A,S.N,-(Y-1)); V.c+=1;","E V=add(S.A,S.N,-(Y-1)); V.c+=2;"),
("(3.1) k の時刻を1つずらす","n=K0(1); a.v[S.pk]=2*Y-1; n.v[S.pk]=2;","n=K0(0); a.v[S.pk]=2*Y-1; n.v[S.pk]=2;"),
("(3.1) k の係数","a.v[S.pk]=2*Y-1; n.v[S.pk]=2;","a.v[S.pk]=2*Y+1; n.v[S.pk]=2;"),
("(3.1) j=0 に固定","V.v[j]+=1;","W.ub[j]=0;"),
("(3.2) を -2 以下に強める","V.c+=1; int z=newvar(S,0,INF);","V.c+=2; int z=newvar(S,0,INF);"),
("(3.2) を4つの場合全部に使う","S.m0=o==0||o==2;","S.m0=true;"),
("(3.3) A の上限を1減らす","nx+(m+1)*(m+1)-1;","nx+(m+1)*(m+1)-2;"),
("(3.3) p>=2","nx?1:0,INF","nx?2:0,INF"),
("(3.3) A を符号逆","e.v[z]=1; e.c-=","e.v[z]=1; e.c+="),
("(3.3) nx を2倍に数える","W.c[i]+=nx;W.mm[i]+=nx;W.pr[i]+=nx;","W.c[i]+=2*nx;W.mm[i]+=2*nx;W.pr[i]+=2*nx;"),
("(3.3) m を1多く","W.xl+=m;","W.xl+=m+(nx>0);"),
("(3.4) 3k→2k","r.V.v[S.pd]=3;","r.V.v[S.pd]=2;"),
("(3.4) 定数","r.V=K0(1); r.V.v[S.pd]=3;","r.V=K0(2); r.V.v[S.pd]=3;"),
("R の最初の請求","r.L=Y-3;","r.L=Y-2;"),
("R の x−1 の B を hasY 後も禁止","if(h==Y-2&&!S.hasY)return;","if(h==Y-2)return;"),
("束の b' の係数","s2=add(add(K0(0),a,2*Y-1),bf,2*Y+1)","s2=add(add(K0(0),a,2*Y-1),bf,2*Y+2)"),
("費用+1","return l+t;}","return l+t+1;}")]
data=open('gs.txt').read()
for n,a,b in M:
    c=src.count(a)
    if c!=1: print(n,'出現',c); continue
    open('m.cpp','w').write(src.replace(a,b)); subprocess.run(['g++','-O1','-DGUIDE','-o','mutbin','m.cpp'],check=True)
    r=subprocess.run('timeout 30 ./mutbin',shell=True,input=data,capture_output=True,text=True); print(n,'|',(r.stdout.strip().split('\n') or [''])[-1],r.stderr[:80],flush=True)
