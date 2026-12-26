// Independent scorer of c' (paper v4 §2, §5.1) + scanner + mutation search. Written from the definitions only.
// usage: sc scan HYP < words        HYP = q11 | b10 | a9   -> prints guide lines "x word kinds" to stdout, stats to stderr
//        sc mut HYP need1 need2 iters seed < words   -> mutation search (need1: x-1 in T2, need2: x-2 in T2), prints guide lines of accepted words
#include <bits/stdc++.h>
using namespace std;
struct Sc{ string w,k; vector<int> u; map<int,int> c; set<int> T1,T2; };
static void score(const string&w0,Sc&S){ string w=w0; int h=0,m=0; for(char ch:w){h+=ch=='+'?1:-1;m=max(m,h);} w+=string(m-h+12,'+');
  int n=w.size(); vector<int>u(n+1); u[0]=0; for(int i=0;i<n;i++)u[i+1]=u[i]+(w[i]=='+'?1:-1); vector<int>ch(n,0); // bit0 A, bit1 B
  for(int t=0;t<n;t++)if(w[t]=='+'){ int q=u[t],L=q-1; long acc=0; int smin=-1; for(int s=t-1;s>=0;s--){acc+=u[s]-L; if(u[s]==L&&acc==-1)smin=s;} if(smin<0)continue;
      int a=-1; for(int i=t-1;i>=0;i--)if(w[i]=='-'&&u[i]==q+1){a=i;break;}
      if(a>=0){ if(ch[a]&1){fprintf(stderr,"A twice?!\n");exit(3);} ch[a]|=1; }
      else { int b=-1; for(int i=smin;i<t;i++)if(w[i]=='-'&&u[i]==L){b=i;break;} if(b<0){fprintf(stderr,"no B target?!\n");exit(3);} if(ch[b]&2){fprintf(stderr,"B twice?!\n");exit(3);} ch[b]|=2; } }
  S.w=w; S.k.assign(n,'.'); S.u=u; S.c.clear();S.T1.clear();S.T2.clear();
  for(int i=0;i<n;i++)if(w[i]=='-'){ S.k[i]="uabd"[ch[i]]; S.c[u[i]]+=ch[i]==0?4:ch[i]==3?0:1; if(ch[i]==3){ if(i+1<n&&w[i+1]=='+')S.T1.insert(u[i]); else S.T2.insert(u[i]); } } }
static int cp(const Sc&S,int h){ auto it=S.c.find(h); int c=it==S.c.end()?0:it->second; return c-2*(int)S.T2.count(h-1); }
struct Hyp{ vector<int>req,forb; int lo,K; };
static Hyp gethyp(const char*s){ if(!strcmp(s,"q11"))return {{-2,0,1},{-1},-6,11}; if(!strcmp(s,"a9"))return {{-2,0,1},{-1},-5,9}; if(!strcmp(s,"b10"))return {{-3,0,1},{-1,-2},-7,10}; if(!strcmp(s,"c14"))return {{-1,0,1},{},-6,14}; exit(9); }
static bool holds(const Sc&S,const Hyp&H,int x){ for(int r:H.req)if(!S.T1.count(x+r))return false; for(int r:H.forb)if(S.T1.count(x+r))return false; return true; }
static int sum(const Sc&S,const Hyp&H,int x){ int s=0; for(int h=x+H.lo;h<=x;h++){int v=cp(S,h); if(v<0){fprintf(stderr,"c'<0 !! %s\n",S.w.c_str());exit(4);} s+=v;} return s; }
static bool O2=getenv("O2"); static bool isO2(const Sc&S,int x){ int dy=-1,d1=-1; for(size_t i=0;i+1<S.w.size();i++)if(S.k[i]=='d'&&S.w[i+1]=='+'){ if(S.u[i]==x+1)dy=i; if(S.u[i]==x)d1=i; } return d1>dy; }
static map<int,long> qcount; static long npos=0; static int gmin=999; static string gminw; static int minT2a=999,minT2b=999,minT2ab=999;
static int qmask(const Sc&S,const Hyp&H,int x){ int m=0; for(int h=H.lo-1;h<=-1;h++)if(S.T2.count(x+h))m|=1<<(h-(H.lo-1)); return m; }
static void emit(const Sc&S,const Hyp&H,int x,bool pr){ int s=sum(S,H,x); npos++; qcount[qmask(S,H,x)]++; if(s<gmin){gmin=s;gminw=S.w;} bool a=S.T2.count(x-1),b=S.T2.count(x-2); if(a)minT2a=min(minT2a,s); if(b)minT2b=min(minT2b,s); if(a&&b)minT2ab=min(minT2ab,s);
  if(s<H.K){ printf("VIOLATION x=%d sum=%d %s\n",x,s,S.w.c_str()); fprintf(stderr,"VIOLATION x=%d sum=%d %s\n",x,s,S.w.c_str()); }
  if(pr)printf("%d %s %s\n",x,S.w.c_str(),S.k.c_str()); }
int main(int ac,char**av){ Hyp H=gethyp(av[2]); vector<string> ws; string l; while(getline(cin,l))if(l.size()>=4)ws.push_back(l); Sc S;
  if(!strcmp(av[1],"scan")){ for(auto&w:ws){ score(w,S); for(int x:S.T1)if(holds(S,H,x))emit(S,H,x,true); } }
  else { int n1=atoi(av[3]),n2=atoi(av[4]); long it=atol(av[5]); mt19937 g(atoi(av[6])); int every=ac>7?atoi(av[7]):50;
    auto obj=[&](const Sc&S,int&bx)->int{ int best=1000000; bx=0; // lower is better; qualified positions give sum, else large penalty with partial credit
      for(int x:S.T1){ int pen=0; for(int r:H.req)if(!S.T1.count(x+r))pen+=1000; for(int r:H.forb)if(S.T1.count(x+r))pen+=1000; if(n1&&!S.T2.count(x-1))pen+=300; if(n2&&!S.T2.count(x-2))pen+=300; if(O2&&pen<1000&&!isO2(S,x))pen+=250; if(pen>=1000&&pen>=best)continue; int s=0; for(int h=x+H.lo;h<=x;h++)s+=max(0,cp(S,h)); if(pen+s<best){best=pen+s;bx=x;} } return best; };
    long acc=0; for(long i=0;i<it;){ string w=ws[g()%ws.size()]; score(w,S); int bx; int cur=obj(S,bx); double T=3.0;
      for(int st=0;st<4000&&i<it;st++,i++){ string v=w; int nm=1+g()%3; for(int z=0;z<nm;z++){ int n=v.size(); if(n<8)break; int p=g()%n; switch(g()%6){ case 0: v[p]=v[p]=='+'?'-':'+'; break; case 1: v.insert(p,1,"+-"[g()%2]); break; case 2: v.erase(p,1); break; case 3: if(p+1<n)swap(v[p],v[p+1]); break; case 4: { int len=1+g()%6; if(v.size()<800)v.insert(p,v.substr(p,len)); break; } case 5: { int len=1+g()%4; if(p+len<n)v.erase(p,len); break; } } }
        if(v.size()>850||v.size()<8)continue; score(v,S); int nx; int nw=obj(S,nx); T=max(0.3,T*0.999);
        if(nw<=cur||exp((cur-nw)/T)*4294967296.0>g()){ w=v;cur=nw; if(nw<250){ acc++; for(int x:S.T1)if(holds(S,H,x)&&(!n1||S.T2.count(x-1))&&(!n2||S.T2.count(x-2))&&(!O2||isO2(S,x)))emit(S,H,x,acc%every==0); } } } } }
  fprintf(stderr,"positions %ld  min sum %d  (min with x-1 in T2: %d, x-2 in T2: %d, both: %d)  distinct Q sets %zu\n min word: %s\n",npos,gmin,minT2a,minT2b,minT2ab,qcount.size(),gminw.c_str());
  for(auto&p:qcount)fprintf(stderr," Q%d:%ld",p.first,p.second); fprintf(stderr,"\n"); }
