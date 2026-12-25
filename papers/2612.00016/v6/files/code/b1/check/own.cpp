// 自分の検査器。払いは §2 の定義どおり（証人は窓の和を直接足して探す）。
#include <bits/stdc++.h>
using namespace std;
map<int,int> SQ; long nw=0,np=0,nR=0,nM=0,nPre=0,npend=0,nund=0,nexc=0,ndeep=0; map<string,long> bad; map<int,array<int,3>> mn; // Q → 最小の pre(M), pre(R), 全体
map<int,long> cntQ;
void B(const char*s,const string&w,int x){ if(bad[s]++<3) printf("NG %s x=%d %s\n",s,x,w.c_str()); }
void test(string w){ {int h=0,m=0;for(char c:w){h+=c=='+'?1:-1;m=max(m,h);} w+=string(m-h+12,'+');} int n=w.size(); nw++;
  vector<int> u(n+1),na(n),nb(n),sg(n,-1); for(int i=0;i<n;i++)u[i+1]=u[i]+(w[i]=='+'?1:-1);
  for(int t=0;t<n;t++)if(w[t]=='+'){ int q=u[t],sum=0,s=-1; for(int i=t-1;i>=0;i--){sum+=u[i]-(q-1); if(u[i]==q-1&&sum==-1)s=i;} // 一番早い証人まで
    if(s<0)continue; int c=-1; for(int i=t-1;i>=0;i--)if(w[i]=='-'&&u[i]==q+1){c=i;break;}
    if(c>=0){na[c]++;continue;} for(int i=s;i<t;i++)if(w[i]=='-'&&u[i]==q-1){nb[i]++;sg[i]=s;break;} }
  map<int,int>T1,T2,f; for(int i=0;i<=n;i++)f.emplace(u[i],i);
  for(int i=0;i<n;i++)if(na[i]&&nb[i])(w[i+1]=='+'?T1:T2)[u[i]]=i;
  auto unit=[&](int i){return na[i]+nb[i]==0?4:na[i]+nb[i]==1?1:0;};
  for(auto&pr:T1){ int x=pr.first,dx=pr.second; if(!T1.count(x+1)||T1.count(x-1))continue; int dy=T1[x+1]; bool R=dy<dx; np++; (R?nR:nM)++;
    int Q=0; for(int h=x-6;h<x;h++)if(T2.count(h))Q|=1<<(h-x+6);
    int tot=0,pre=0,aft=0; for(int i=0;i<n;i++)if(w[i]=='-'&&u[i]>=x-5&&u[i]<=x){tot+=unit(i); (i<=dx?pre:aft)+=unit(i);} int q2=2*__builtin_popcount(Q); tot-=q2;pre-=q2;
    if(!mn.count(Q))mn[Q]={999,999,999}; auto&m=mn[Q]; m[R]=min(m[R],pre); m[2]=min(m[2],tot); cntQ[Q]++;
    if(tot<8)B("theorem",w,x); if(tot!=pre+aft)B("4.2",w,x);
    if(!(Q>>5&1)){ nPre++; if(pre<SQ[Q])B("sQ",w,x); } 
    // 補題 TII を d_x までの分で（h−1 ∈ T_2, h ≤ x−1）
    for(int h=x-5;h<=x;h++)if(T2.count(h-1)){ int e=f[h+1]-1,s=sg[T2[h-1]]; if(h<x&&e>=dx)B("win",w,x); int A=0,mo=0,D0=0,D2=0,c=0; for(int i=s;i<e;i++)A+=max(0,h-1-u[i]); int L=h<x?dx:n-1;
      for(int i=0;i<=L;i++)if(w[i]=='-'&&u[i]==h){mo+=i<s||i>=e;D0+=unit(i)==4;D2+=unit(i)==0;c+=unit(i);} if(A<4||c-2!=A-4+mo+3*D0+1-D2)B("TII",w,x); }
    // 払いは d_x より後に来ない（A: h ≤ x−1、B: h ≤ x−2）: 語を d_x+1 で切っても払いが同じ、は因果から明らか。払う上りの時刻で直接見る
    for(int ord=0;ord<2;ord++){ // ord 0: 本来の順序（M: d_y から, R: d_x から）, 1: X
      int ts=(ord||R)?dx:dy; set<int> need; for(int h=x-5;h<x;h++)if(T2.count(h)&&!(ord&&h==x-1))need.insert(h); if(!ord){need.insert(x); if(R)need.insert(x+1);}
      auto D=[&](int h){return h==x?dx:h==x+1?dy:T2[h];}; for(int h:need)if(D(h)>ts)B("need",w,x);
      map<int,int> la; int mxr=-999; // [t,ts] の一番左の到着
      for(int t=ts;t>=0;t--){ if(t<ts&&w[t]=='+')la[u[t]+1]=t; mxr=max(mxr,u[t]);
        int top=-999; for(int h:need)if(D(h)<t)top=max(top,h);
        for(int h=x-5;h<=x;h++)if(T2.count(h-1)&&top>=h+1){ npend++; int e=f[h+1]-1; for(int i=t;i<=ts;i++)if(w[i]=='-'&&u[i]==h&&i<=e)B("pend",w,x); }
        if(u[t]>=x-5)for(int h:need)if(h<x&&D(h)<t){ nund++; int d=D(h),fr=f[h+2]-1,s=sg[d],z=0; if(!(s<=d&&u[s]==h&&d<t))B("und0",w,x); for(int i=s;i<fr;i++)z+=u[i]-h; if(z!=-1)B("undS",w,x);
          bool one=u[t]<h+2&&la.count(h+2)&&la[h+2]==fr&&fr+1>t, two=fr+1<=t; if(!(one||two))B("undcase",w,x); if(two)for(int k=u[t]+1;k<=h+2;k++){bool ok=false;for(int i=fr+1;i<t;i++)ok|=w[i]=='-'&&u[i]==k; if(!ok)B("undpath",w,x);}
          if(R&&!ord&&h==x-1&&!la.count(x+1)){nexc++; if(!two)B("exc",w,x);} } } }
    // 深い束の形
    for(int i=1;i<=max(dx,dy);i++)if(u[i]==x-6&&u[i-1]==x-5){int k=i,b=0;while(k<n&&u[k]<=x-6){b+=x-6-u[k];k++;} int j=(k-i-1)/2; ndeep++; if((b-j)%2||b<j||b>j*j)B("deep",w,x);}
  } }
int main(int c,char**v){ for(ifstream g("sq.txt");;){int q,s;if(!(g>>q>>s))break;SQ[q]=s;}
  if(string(v[1])=="enum"){int lo=atoi(v[2]),hi=atoi(v[3]);for(int n=lo;n<=hi;n++)for(long b=0;b<1L<<(n-1);b++){string w(n,'+');w[n-1]='-';for(int i=0;i<n-1;i++)if(b>>i&1)w[i]='-';test(w);}}
  else { mt19937 g(atoi(v[2])); double T=atof(v[3]); vector<string> ws; string s; while(cin>>s)if(s.size()>=12&&s.size()<450)ws.push_back(s); shuffle(ws.begin(),ws.end(),g); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; set<string> seen;
    size_t base=ws.size(); for(size_t i=0;i<base&&el()<T/2;i++)test(ws[i]); long hit=0;
    while(el()<T){ string w=ws[g()%ws.size()]; int k=1+g()%3; while(k--&&w.size()>12){int p=g()%w.size(); switch(g()%5){case 0:w[p]^='+'^'-';break;case 1:w.erase(p,1+g()%3);break;case 2:w.insert(p,g()%2?"+-":"-+");break;case 3:w.insert(p,1,"+-"[g()%2]);break;default:{int q=g()%w.size(),l=1+g()%8;w.insert(p,w.substr(q,l));}}} if(w.size()>460||!seen.insert(w).second)continue; long o=np; test(w); if(np>o&&ws.size()<400000)ws.push_back(w),hit++; } }
  printf("words %ld pairs %ld M %ld R %ld sQ-tests %ld pend %ld unread %ld exc(R,!hasY,x-1) %ld deep %ld\n",nw,np,nM,nR,nPre,npend,nund,nexc,ndeep); for(auto&p:bad)printf("BAD %s %ld\n",p.first.c_str(),p.second);
  if(c>4)for(auto&p:mn){printf("Q=");for(int i=0;i<6;i++)if(p.first>>i&1)printf("%d,",i-6);printf(" n=%ld sQ=%d min pre M %d R %d total %d\n",cntQ[p.first],SQ.count(p.first)?SQ[p.first]:-1,p.second[0],p.second[1],p.second[2]);} }
