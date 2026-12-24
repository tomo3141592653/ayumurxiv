# なぞる版で、変数の範囲だけ本番（なぞらない版）と同じ自由な範囲に戻す。本物の語が残るはず。続けて範囲を狭めた版が気づかれるか
import subprocess
s=open('gbig.cpp').read()
def r(s,a,b,c=1): assert s.count(a)==c,(a,s.count(a)); return s.replace(a,b)
s=r(s,"if(o==0){va=newvar(T,na,na);","if(o==0){va=newvar(T,1,INF);")
s=r(s,"T.pk=newvar(T,kk,kk);int z=newvar(T,na-1-kk,na-1-kk),y=newvar(T,nb-1,nb-1);","T.pk=newvar(T,0,INF);int z=newvar(T,0,INF),y=newvar(T,0,INF);")
s=r(s,"T.pd=newvar(T,kd,kd);int z=newvar(T,na-kd,na-kd);","T.pd=newvar(T,1,INF);int z=newvar(T,1,INF);")
s=r(s,"j0=j1=J;B0=B1=ar-J;","")
s=r(s,"run(na,na,nb,nb,k0,q+1);","for(int oo=0;oo<4;oo++){ONLY=oo;long l0=leaves;leaves=0;run(0,INF,0,INF,-1,q+1);int tr=REV?(na==0?0:dy>q?2:1):(!nb?0:na==k0?1:dy0?2:3); if(oo==tr&&!leaves){wrong++;} if(oo!=tr&&leaves)other++; leaves=(oo==tr?leaves:0)+l0;}")
s=r(s,"for(int o=0;o<4;o++){ St S=S0;","for(int o=0;o<4;o++){ if(o!=ONLY)continue; St S=S0;")
s=r(s,"static bool dy0;","static bool dy0; static int ONLY; static long wrong=0,other=0;")
s=r(s,'printf("なぞった組','printf("正しい場合で切られた %ld 別の場合でも残る %ld ",wrong,other); printf("なぞった組')
data=open('gsel.txt').read()
L=[l for l in data.split('\n') if l and len(l.split()[1])<=260]; import random; random.Random(2).shuffle(L); d='\n'.join(L[:9000])+'\n'
def go(n,s):
    open('m.cpp','w').write(s); subprocess.run(['g++','-O2','-DGUIDE','-o','mutbin','m.cpp'],check=True)
    p=subprocess.run('timeout 50 ./mutbin',shell=True,input=d,capture_output=True,text=True); print(n,p.returncode,p.stdout.strip().split('\n')[-1],p.stderr[:80],flush=True)
go('自由な範囲',s)
go('R の z を 2 以上に',s.replace("k1<INF?a0-k0:1,","k1<INF?a0-k0:2,"))
go('M の 4 つめの場合 y0=2',s.replace("y0=o==3?1:0","y0=o==3?2:0"))
go('深い束 B>=1',s.replace("j1=INF,B0=0","j1=INF,B0=1"))
go('届く束 k>=1',s.replace("T.pk=newvar(T,0,INF)","T.pk=newvar(T,1,INF)"))
