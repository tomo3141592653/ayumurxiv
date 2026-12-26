// x−6 の窓の主張を、T_2 のどの高さ q でも語で直接確かめる（q = x−6 にあたる）。払いは定義から数える。
// 主張: q ∈ T_2、c′(q+1) := c(q+1) − 2 が「f_{q+2} より後の q+1 からの下りの数 + 3·D_0(q+1)」に等しいとき、f_{q+2} より前の q+1 からの下りは 3 本以下で、
// その後の q 以下の束は、2 時刻以上のものが高々 1 つ、あれば (q, q−1, q−2, q−1, q)。 弱い形（本文で使う分）: 2 時刻以上の束は高々 1 つ。
// 使い方: ./window 総当たりの長さ 変異の回数 種 < 語（1行1つ）
#include <bits/stdc++.h>
using namespace std; typedef vector<signed char> W; static long long words=0,t2=0,hit=0,hit1=0,bad=0,badw=0; static map<int,long long> hn;
static void test(const W&w0){ words++; W w=w0; int h=0,m=0; for(int c:w){h+=c;m=max(m,h);} for(int i=0;i<m-h+8;i++)w.push_back(1);
  int n=w.size(); static vector<int> u; u.assign(n+1,0); for(int i=0;i<n;i++)u[i+1]=u[i]+w[i]; vector<char> A(n,0),B(n,0);
  for(int r=0;r<n;r++)if(w[r]>0){ int q=u[r],s=0,sg=-1,d=-1; for(int i=r-1;i>=0;i--){ s+=u[i]-(q-1); if(u[i]==q-1&&s==-1)sg=i; if(d<0&&w[i]<0&&u[i]==q+1)d=i; } if(sg<0)continue;
    if(d>=0)A[d]=1; else for(int i=sg;i<r;i++)if(w[i]<0&&u[i]==q-1){B[i]=1;break;} }
  for(int d=0;d+1<n;d++)if(w[d]<0&&w[d+1]<0&&A[d]&&B[d]){ int q=u[d]; t2++; int f=-1; for(int i=0;i<=n;i++)if(u[i]==q+2){f=i;break;} if(f<0)continue;
    int c=0,D0=0,out=0,nb=0,big=0; bool shape=true; for(int i=0;i<n;i++)if(w[i]<0&&u[i]==q+1){ int k=A[i]+B[i]; c+=k==0?4:k==1; D0+=k==0; if(i>f)out++; else { nb++; int e=i+1; while(e<=n&&u[e]<=q)e++; int L=e-i-1; if(L>1){big++; if(!(L==5&&u[i+2]==q-1&&u[i+3]==q-2&&u[i+4]==q-1))shape=false;} } }
    if(c-2!=out+3*D0)continue; hit++; if(big)hit1++; hn[nb]++; if(big>1){badw++;} if(big>1||nb>3||!shape){ if(bad++<3){ for(int x:w0)putchar(x>0?'+':'-'); printf(" q=%d n=%d big=%d\n",q,nb,big);} } } }
int main(int ac,char**av){ int L=atoi(av[1]); long M=atol(av[2]); mt19937 g(atoi(av[3]));
  for(int l=8;l<=L;l++)for(long b=0;b<(1L<<(l-1));b++){ W w(l); for(int i=0;i<l-1;i++)w[i]=(b>>i&1)?1:-1; w[l-1]=-1; test(w); }
  printf("総当たり 長さ≤%d: 語 %lld、T_2 の高さ %lld、仮定を満たす %lld（束あり %lld）、違反 %lld\n",L,words,t2,hit,hit1,bad);
  vector<W> S; string s; while(getline(cin,s)){ W w; for(char c:s)if(c=='+'||c=='-')w.push_back(c=='+'?1:-1); if(w.size()>5&&w.size()<400)S.push_back(w);} for(auto&w:S)test(w);
  printf("集めた語 %zu まで: 仮定を満たす %lld、違反 %lld\n",S.size(),hit,bad); auto t0=time(0);
  for(long i=0;i<M&&S.size()&&time(0)-t0<45;i++){ W w=S[g()%S.size()]; int k=1+g()%4; while(k--){ int a=g()%w.size(); int op=g()%4; if(op==0)w[a]=-w[a]; else if(op==1){int b=g()%w.size();swap(w[a],w[b]);} else if(op==2){ signed char x=g()%2?1:-1; w.insert(w.begin()+a,{x,(signed char)-x}); } else if(w.size()>20)w.erase(w.begin()+a,w.begin()+min<size_t>(w.size(),a+2)); } test(w); }
  printf("変異まで: 語 %lld、T_2 の高さ %lld、仮定を満たす %lld（束あり %lld）、違反 %lld（2つ以上の束 %lld）。f より前の下りの本数:",words,t2,hit,hit1,bad,badw); for(auto&p:hn)printf(" %d:%lld",p.first,p.second); puts(""); }
