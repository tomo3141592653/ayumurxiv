# わざと間違えた版をなぞる検査が見つけるか（検査の感度）
import subprocess,re
src=open('indep1.cpp').read(); chk=open('check2.cpp').read()
M=[("H 基準の請求 V を 1 ずらす","-L*(s.N.k-Nr.k)+1; for(int i=0;i<MV;i++)v.c[i]=s.U.c[i]-Ur.c[i]-L*","-L*(s.N.k-Nr.k)+2; for(int i=0;i<MV;i++)v.c[i]=s.U.c[i]-Ur.c[i]-L*",[0]),
("(3.1) の定数","e.k=Udx.k-s.aU[7].k+1;","e.k=Udx.k-s.aU[7].k+2;",[3]),
("(3.2) を <= -2 に","int sl=newVar(s,0,INF,v); e.c[sl]=1; ok","int sl=newVar(s,1,INF,v); e.c[sl]=1; ok",[3]),
("(3.3) の上限を 1 減らす","nx+(mm+1)*(mm+1)-1 : 0","nx+(mm+1)*(mm+1)-2 : 0",[2]),
("(3.3) n_x の重みを倍に","n.c[5]+=nx;","n.c[5]+=2*nx;",[2]),
("D_2 が来る余りを忘れる","else may=inQ(h)||h<=-2;","else may=0;",[0,2]),
("余り 2 を忘れる","(inQ(h-1)?2:0)+may","(inQ(h-1)?1:0)+may",[0,2]),
("p の代わりにいつも m","PH>=h+1?s.m[i]:s.p[i]","s.m[i]",[0,2]),
("窓の表 +1","WT[h+5][Z]=(uint8_t)min(255,","WT[h+5][Z]=(uint8_t)min(255,1+",[0,2]),
("未読 D2 は h+3 まで","bool c2=s.H>=h+2;","bool c2=s.H>=h+3;",[0,2]),
("深いブロック b<=j(j-1)/2-1","int mxb=s.ub[j]*(s.ub[j]-1)/2;","int mxb=max(0,s.ub[j]*(s.ub[j]-1)/2-1);",[0]),
("x-6 の窓 n<=1","if(n>3)return true;","if(n>1)return true;",[0]),
("R: 請求 V を 1 up-dip ずらす","Nr.c[k]-=2; Ur.c[k]-=1; addReq(s,-1","Nr.c[k]-=2; Nr.k-=1; Ur.c[k]-=1; addReq(s,-1",[1]),
("P に d_x 前も足す","int P=s.frozen?s.P:","int P=0?s.P:",[2,3]),
("x+1 未訪問の B を禁じる","s.seen1||ORD=='X'","s.seen1",[0])]
for name,a,b,ords in M:
    assert src.count(a)>=1,(name,src.count(a)); open('mut.cpp','w').write(src.replace(a,b)); open('mutc.cpp','w').write(chk.replace('#include "indep1.cpp"','#include "mut.cpp"'))
    subprocess.run('g++ -O2 -march=native -std=c++17 -w -include cmath -o mut mutc.cpp',shell=True,check=True)
    res='見つからない'
    for args in (['file','seedL.txt'],['plant','1','15','seedR.txt','seedM.txt'],['rand','1','10','0'],['grow','seedM.txt','1','10'],['grow','seedR.txt','1','10']):
        r=subprocess.run(['./mut']+args,capture_output=True,text=True).stdout
        f=re.search(r'FAILS=(\d+)',r); f=int(f.group(1)) if f else -1
        if f: res=f'{args[0]} {args[-1] if args[0]!="plant" else ""}: fails={f}'; break
    print(name,'|',res,flush=True)
