// 本物の語を別の作り方で作り、払いを定義から計算して "g x 語 払い" を出す（guide.py・back.cpp と別の実装）。
// gen ex L        : 長さ ≤ L の全部の語（後ろの上りは足す）
// gen an 種 秒 g l1 : 評価 Σc′ を下げる焼きなましで通った組（種は乱数の語から）。l1=1 は x−1 ∈ T_1
#include <bits/stdc++.h>
using namespace std; typedef vector<char> W; static unordered_set<string> seen; static mt19937_64 R; static map<array<int,3>,long> cnt; static map<array<int,2>,int> mn;
struct An{vector<int>u; string k; set<int>T1,T2; map<int,int>c;};
static void an(const string&w,An&r){ int n=w.size(); r.u.assign(n+1,0); r.k.assign(n,'u'); r.T1.clear();r.T2.clear();r.c.clear();
  for(int i=0;i<n;i++)r.u[i+1]=r.u[i]+(w[i]=='+'?1:-1); vector<char>A(n),B(n); auto&u=r.u;
  for(int t=0;t<n;t++)if(w[t]=='+'){ int q=u[t]; long s=0; int wit=-1; for(int i=t-1;i>=0;i--){s+=u[i]-(q-1); if(u[i]==q-1&&s==-1)wit=i;} if(wit<0)continue; // s は [i,t) の和
      int d=-1; for(int i=t-1;i>=0;i--)if(w[i]=='-'&&u[i]==q+1){d=i;break;} if(d>=0){A[d]=1;continue;}
      for(int i=wit;i<t;i++)if(w[i]=='-'&&u[i]==q-1){B[i]=1;break;} }
  for(int i=0;i<n;i++){ if(w[i]=='+'){r.k[i]='.';continue;} int z=A[i]+2*B[i]; r.k[i]="uabd"[z]; r.c[u[i]]+=z==0?4:z==3?0:1; if(z==3)(w[i+1]=='+'?r.T1:r.T2).insert(u[i]); } }
static string close(string w){int h=0,m=0;for(char c:w){h+=c=='+'?1:-1;m=max(m,h);} return w+string(m-h+12,'+');}
static int emit(const string&w0,int G=-1,int l1=-1){ string w=close(w0); An r; an(w,r); int best=999;
  for(int x:r.T1)for(int g:{0,2,3,4})if(r.T1.count(x+g)){ if(G>=0&&g!=G)continue; bool ok=true; for(int j=1;j<g;j++)if(r.T1.count(x+j))ok=false; if(!ok)continue; bool l=g&&r.T1.count(x-1); if(l1>=0&&l!=(bool)l1)continue;
    int s=0; for(int h=x-5;h<x+g;h++)s+=(r.c.count(h)?r.c[h]:0)-2*(int)r.T2.count(h-1); best=min(best,s);
    if(G>=0&&s>45)continue; // 値の大きいものは切り方の試しにならない
    string key=to_string(g)+" "+to_string(x)+" "+w; if(!seen.insert(key).second)continue; cnt[{g,l,(int)r.T2.size()>0}]++; auto it=mn.find({g,l}); if(it==mn.end()||it->second>s)mn[{g,l}]=s; printf("%d %d %s %s\n",g,x,w.c_str(),r.k.c_str()); }
  return best; }
int main(int c,char**v){ string m=v[1]; if(m=="ex"){int L=atoi(v[2]); for(int n=6;n<=L;n++)for(long b=0;b<1L<<(n-2);b++){ string w="";for(int i=0;i<n-2;i++)w+=(b>>i&1)?'+':'-'; w+="-"; 
        // D_2 は少なくとも2本: 粗い前検査なし
        emit(w); } }
  else { R.seed(atol(v[2])); double T=atof(v[3]); int G=atoi(v[4]),l1=atoi(v[5]); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    // もと: 標準入力の語
    vector<string> base; string s; while(getline(cin,s))if(s.size()>20&&s.size()<330)base.push_back(s);
    while(el()<T){ string w=base[R()%base.size()]; int e=emit(w,G,l1); double t=3; for(int it=0;it<400&&el()<T;it++){ string y=w; int k=1+R()%3; while(k--){ int i=R()%y.size(); switch(R()%6){case 0:y[i]=y[i]=='+'?'-':'+';break;case 1:y.insert(i,1,R()%2?'+':'-');break;case 2:if(y.size()>15)y.erase(i,1);break;case 3:{int j=R()%y.size();swap(y[i],y[j]);break;}case 4:{int l=2+2*(R()%4);y.insert(i,y.substr(i,l));break;}case 5:{int l=2+2*(R()%4);if(y.size()>40)y.erase(i,l);break;}} }
          if(y.size()>420)continue; int f=emit(y,G,l1); if(f<=e||(f<999&&exp((e-f)/t)>(R()%1000)/1000.)){w=y;e=f;} t=max(.5,t*.992);} } }
  for(auto&a:cnt)fprintf(stderr,"g=%d L1=%d T2あり=%d: %ld 組\n",a.first[0],a.first[1],a.first[2],a.second); for(auto&a:mn)fprintf(stderr,"最小 g=%d L1=%d: %d\n",a.first[0],a.first[1],a.second); }
