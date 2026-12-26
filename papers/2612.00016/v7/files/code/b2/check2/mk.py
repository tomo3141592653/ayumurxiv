"""新しい切り方を一か所ずつ壊した版を作る（なぞる検査用）。"""
import subprocess
s=open('gnew.cpp').read()
M={'topge':('top>=h+1?S.mm','top>=h?S.mm'),'topplus':('-__builtin_clz(un)-OF); }','-__builtin_clz(un)-OF+1); }'),'topreq':('top=max(top,(int)S.q[i].L);','top=max(top,(int)S.q[i].L+1);'),
'sum2':('h,h+1)+C]','h,h+1)+C-1]'),'sum0':('h,h+1)+C]','h,h+1)+C+1]'),'a_u':('for(int k=S.u+1;k<=min(h+2,Y-1)','for(int k=S.u;k<=min(h+2,Y-1)'),'a_h3':('k<=min(h+2,Y-1)','k<=min(h+3,Y-1)'),
'V0':('V=add(V,n,-h); V.c+=1;','V=add(V,n,-h);'),'V2':('V=add(V,n,-h); V.c+=1;','V=add(V,n,-h); V.c+=2;'),'maxhle':('&&S.maxh<h)return true;','&&S.maxh<=h)return true;'),'r1':('add(S.A,S.rA[i+2],-1),n=add(S.N,S.rN[i+2],-1)','add(S.A,S.rA[i+1],-1),n=add(S.N,S.rN[i+1],-1)'),
'no2':('if(S.maxh>=h+2){','if(S.maxh>=h+2&&S.u>=h+2){'),'no1':('if(S.u<h+2){','if(S.u<h+2&&S.maxh<h+2){'),'mh1':('ix(Z,min(S.maxh,h+1),h,S.u)','ix(Z,min(S.maxh,h),h,S.u)'),'nosub':('S.u); for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]); }','S.u); for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]); m+=1; }'),
'sl':('(Q[i-1]?2:0)+(dposs(S,i)&&h<=S.maxh?1:0)','(Q[i-1]?2:0)'),'slQ':('l-S.c[i]+(Q[i-1]?2:0)','l-S.c[i]+(Q[i-1]?1:0)'),'L1nd':('return h<-1||(h==-1&&g==0)||must(h);','return h<-1||(h==-1&&g==0)||(h==0&&g>0);'),'L1must':('||(h==-1&&L1);}','||(h==-2&&L1);}')}
for k,(a,b) in M.items():
    assert s.count(a)==1,(k,s.count(a)); open(f'm_{k}.cpp','w').write(s.replace(a,b)); subprocess.run(['g++','-O3','-march=native','-w','-DGUIDE','-o',f'm_{k}',f'm_{k}.cpp'],check=True)
