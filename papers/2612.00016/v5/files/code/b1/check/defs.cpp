// 点検用: 定義だけから払いを計算し、proof.md の (1.1)-(3.4) と変数の範囲を1語ずつ確かめる。
// ./defs enum N | ./defs file 変異の回数 種 秒 [emit] < 語の一覧
#include <bits/stdc++.h>
using namespace std; typedef vector<int> VI;
long npair[2],nlate,ntop,fails,words_,caseM[4],caseR[3],lowx[8],mh[7],minsum=999,jmax=0; map<string,long> F; bool emitw=false; mt19937 rg;
set<string> seen;
void bad(const char*s,const string&w,int x){ if(F[s]++<2)fprintf(stderr,"NG %s x=%d %s\n",s,x,w.c_str()); fails++; }
int test(string w){ int h=0,m=0; for(char c:w){h+=c=='+'?1:-1;m=max(m,h);} w+=string(m-h+12,'+'); int n=w.size(); words_++;
  VI u(n+1),P(n+1); for(int i=0;i<n;i++)u[i+1]=u[i]+(w[i]=='+'?1:-1); for(int i=0;i<n;i++)P[i+1]=P[i]+u[i];
  VI A(n),B(n); map<int,int> last,f; map<int,VI> at; map<int,int> bs; // bs: 下り→最も早い証人
  for(int t=0;t<n;t++){ if(!f.count(u[t]))f[u[t]]=t; at[u[t]].push_back(t); if(w[t]=='-'){last[u[t]]=t;continue;} int L=u[t]-1,s=-1; for(int c:at[L])if(P[t]-P[c]-L*(t-c)==-1){s=c;break;} if(s<0)continue;
    if(last.count(u[t]+1))A[last[u[t]+1]]++; else {int i=s; while(!(u[i]==L&&w[i]=='-'))i++; B[i]++; bs[i]=s; if(t!=(f.count(u[t]+1)?f[u[t]+1]-1:t))bad("record",w,0);} }
  map<int,int> T1; set<int> T2; map<int,int> c; for(int i=0;i<n;i++)if(w[i]=='-'){int k=A[i]+B[i]; c[u[i]]+=k==0?4:k==1; if(k==2){if(w[i+1]=='+')T1[u[i]]=i; else T2.insert(u[i]);}}
  int best=999; for(auto&pr:T1){int x=pr.first; if(!T1.count(x+1)||T1.count(x-1))continue; int dx=pr.second,dy=T1[x+1];
    int S=0,Sl=0; for(int h=x-5;h<=x;h++){int v=c[h]-2*(int)T2.count(h-1); S+=v; if(h<x)Sl+=v;} best=min(best,S); minsum=min<long>(minsum,S); if(S<8)bad("theorem",w,x); if(Sl<3)bad("S",w,x);
    if(x+1<6)lowx[x+1]++; bool R=dy<dx; npair[R]++; int ts=max(dx,dy);
    if(emitw){ string k; for(int i=0;i<n;i++)k+=w[i]=='+'?'.':"uabd"[A[i]+2*B[i]]; printf("%d %s %s\n",x,w.c_str(),k.c_str()); }
    if(!(f[x]<=dx&&dx<f[x+2]))bad("1.1x",w,x); if(!(f[x+1]<=dy&&dy<f[x+3]))bad("1.1y",w,x);
    for(int i=0;i<n;i++)if(w[i]=='-'&&B[i]){ int h=u[i]; if(h>=x-6&&h<=x-1&&i>=f[x+1])bad("1.2",w,x); if(!(i<f[h+2]))bad("2.2a",w,x); for(int j=bs[i];j<i;j++)if(u[j]!=h+((j-bs[i])&1))bad("2.2b",w,x); if(h==x&&i!=dx)bad("Bx",w,x);} 
    if(!R){ if(f[x+2]<dy){ ntop++; int r=f[x+2]-1,s=0; for(int i=dx;i<r;i++)s+=u[i]-x; int q=dx,a=0; while(q-1>=0&&u[q-1]>=x){q--; a+=u[q]==x+1;} int j=(dx-bs[dx])/2; if(s+j+1!=0||bs[dx]<q||j>a)bad("3.1",w,x); jmax=max<long>(jmax,j);}
      else { nlate++; int r=f[x+2]-1,V=1,p=0,nx=0,m=0,Ar=0; for(int i=bs[dx];i<dy+2;i++)V+=u[i]-x; if(u[dy+1]!=x||u[dy+2]!=x+1)bad("3.3t",w,x);
        for(int i=dy+2;i<r;i++){ if(u[i]>x+1)bad("3.3h",w,x); p+=u[i]==x+1; Ar+=max(0,x-u[i]); if(w[i]=='-'){ if(u[i]==x)nx++; if(u[i]<x&&u[i]>=x-5)m++; if(u[i]<=x&&u[i]>=x-5){ if(B[i])bad("3.3B",w,x); if(i<f[u[i]+1])bad("3.3out",w,x);} } }
        mh[min(m,6)]++; if(V+p-Ar)bad("3.3V",w,x); if(!nx&&(m||Ar))bad("3.3n0",w,x); if(nx&&(p<1||(m<=4&&Ar>nx+(m+1)*(m+1)-1)))bad("3.3A",w,x); }
      if(u[dy-1]==x)for(int s:at[x+1])if(s<dy){int p=0;for(int i=s;i<dy;i++)p+=u[i]-x-1; if(p>-1)bad("3.2",w,x);} }
    else for(int i=0;i<=dx;i++)if(u[i]>x+1)bad("R.h",w,x);
    // 束。t* より前の、高さ >= x の極大の区間
    int e=ts-1; if(R)e=dx; bool first=true; int found=0;
    for(int t=e;t>=0;){ if(u[t]<x){t--;first=false;continue;} int q=t; while(q-1>=0&&u[q-1]>=x)q--; bool comp=q>0; int a=0,b=0,k=-1,n0=0,n1=0,n2=0; long sum=0; bool isF=first&&!R;
      for(int i=q;i<=t;i++){ n0+=u[i]==x;n1+=u[i]==x+1;n2+=u[i]==x+2; if(u[i]>x+2)bad("blk.h",w,x); if(w[i]=='-'){a+=u[i]==x+1;b+=u[i]==x+2;} if(u[i]==x+2&&k<0)k=(i-q-2)/2; sum+=u[i]-x; }
      if(comp){ if(u[q]!=x)bad("blk.start",w,x); if(n0!=a+1||n1!=a+b||n2!=b)bad("blk.count",w,x);
        if(b){ int s=q+2*k+1; if(u[s]!=x+1||u[s+1]!=x+2)bad("blk.k",w,x); if(isF){ int o=a==k?1:u[dy-1]==x?2:3; caseM[o]++; if(o==1&&u[dy-1]!=x+2)bad("c1",w,x); if(o>=2&&a<k+1)bad("c2",w,x); if(o==3&&b<2)bad("c3",w,x);} else if(a<k+1)bad("blk.a",w,x);} else if(isF){caseM[0]++; if(u[dy-1]!=x)bad("c0",w,x);}
        if(R&&dy>=q&&dy<=t){ found++; int kd=(dy-q+1)/2; caseR[first?1:2]++; if((dy-q)%2==0||kd<1||kd>a-1)bad("3.4k",w,x); int z=0; for(int i=q;i<=dy;i++)z+=u[i]-x+1; if(z!=3*kd)bad("3.4s",w,x);} }
      else if(isF||(R&&dy>=q&&dy<=t)||(R&&first)||(dx>=q&&dx<=t))bad("start in block",w,x);
      t=q-1; first=false; }
    if(R&&found!=1)bad("3.4f",w,x);
  } return best; }
int main(int c,char**v){ if(!strcmp(v[1],"enum")){int N=atoi(v[2]); for(int n=1;n<=N;n++)for(long b=0;b<1L<<n;b++){ if(!(b>>(n-1)&1)&&0)continue; string w(n,'+'); for(int i=0;i<n;i++)if(b>>i&1)w[i]='-'; if(w[n-1]=='+')continue; test(w);} }
  else { int M=atoi(v[2]); rg.seed(atoi(v[3])); double T=atof(v[4]); emitw=c>5; auto t0=chrono::steady_clock::now(); vector<string> ws; string s; while(cin>>s)if(s.size()>=12&&s.size()<700&&s.find_first_not_of("+-")==string::npos)ws.push_back(s); shuffle(ws.begin(),ws.end(),rg); for(auto&w:ws)test(w);
    while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<T){ size_t i=rg()%ws.size(); string w=ws[i]; if(w.size()>200)continue; int k=1+rg()%3; while(k--){int p=rg()%w.size(); switch(rg()%5){case 0:w[p]^='+'^'-';break;case 1:w.erase(p,1+rg()%2);break;case 2:w.insert(p,rg()%2?"+-":"-+");break;case 3:w.insert(p,1,"+-"[rg()%2]);break;default:{size_t q=rg()%w.size(); swap(w[p],w[q]);}} if(w.size()<12)break;} if(w.size()<12)continue; if(!emitw&&0)continue; if(!seen.insert(w).second)continue; if(test(w)<30&&ws.size()<200000)ws.push_back(w); if(M&&npair[0]+npair[1]>=M)break; } }
  fprintf(stderr,"語 %ld 組 M %ld (top %ld late %ld) R %ld 最小の和 %ld 失敗 %ld | M の4場合 %ld %ld %ld %ld | R 束 %ld %ld | j最大 %ld | x=-1.. :",words_,npair[0],ntop,nlate,npair[1],minsum,fails,caseM[0],caseM[1],caseM[2],caseM[3],caseR[1],caseR[2],jmax); for(int i=0;i<6;i++)fprintf(stderr," %ld",lowx[i]); fprintf(stderr," | m:"); for(int i=0;i<7;i++)fprintf(stderr," %ld",mh[i]); fprintf(stderr,"\n"); for(auto&p:F)fprintf(stderr,"%s %ld\n",p.first.c_str(),p.second); }
