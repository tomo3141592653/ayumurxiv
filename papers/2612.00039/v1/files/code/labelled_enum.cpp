// Labelled enumeration of symmetric integer T (Lemma 31 normal form, S=T/k) with all conditions,
// connected graph, gcd of minors 1, H^2 = sum_{I,J} (det T[I,J]/k^{|I|-1})^2 + k^2 <= cap.
// Outputs only T whose lattice has >= 2 relation classes (i~l iff rank T[{i,l}, rest] <= 1).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <functional>
typedef long long ll; typedef __int128 LL;
int n; ll cap,k; ll T[8][8]; ll kp[12];
ll detIJ(int I,int J){ int r[8],c[8],m=0,m2=0; for(int i=0;i<n;i++){ if(I>>i&1) r[m++]=i; if(J>>i&1) c[m2++]=i; }
  if(!m) return 1; LL a[8][8]; int s=1; LL pr=1;
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)a[i][j]=T[r[i]][c[j]];
  for(int q=0;q<m-1;q++){ int p=q; while(p<m&&a[p][q]==0)p++; if(p==m) return 0; if(p!=q){ for(int j=0;j<m;j++) std::swap(a[p][j],a[q][j]); s=-s; }
    for(int i=q+1;i<m;i++)for(int j=q+1;j<m;j++) a[i][j]=(a[i][j]*a[q][q]-a[i][q]*a[q][j])/pr; pr=a[q][q]; }
  return (ll)(s*a[m-1][m-1]); }
ll gcdll(ll a,ll b){ a=llabs(a); b=llabs(b); while(b){ll t=a%b;a=b;b=t;} return a; }
// check block of first m indices: returns false if a condition fails; h2 partial, g gcd
bool block(int m,ll&h2,ll&g){ h2=k*k; g=k; int F=1<<m;
  for(int I=1;I<F;I++){ int s=__builtin_popcount(I); for(int J=1;J<F;J++){ if(__builtin_popcount(J)!=s) continue;
     ll d=detIJ(I,J); if(d%kp[s-1]) return false; d/=kp[s-1];
     if(I==J && llabs(d)>k) return false; h2+=d*d; if(h2>cap) return false; g=gcdll(g,d); } }
  return true; }
bool conn(){ int seen=1,ch=1; while(ch){ch=0; for(int i=0;i<n;i++)if(seen>>i&1)for(int j=0;j<n;j++)if(T[i][j]&&!(seen>>j&1)){seen|=1<<j;ch=1;}} return seen==(1<<n)-1; }
bool related(int i,int l){ for(int a=0;a<n;a++) for(int b=a+1;b<n;b++){ if(a==i||a==l||b==i||b==l) continue;
    if(T[i][a]*T[l][b]-T[i][b]*T[l][a]) return false; } return true; }
int nclasses(){ int par[8]; for(int i=0;i<n;i++) par[i]=i; std::function<int(int)> f; 
  int c=n; for(int i=0;i<n;i++) for(int l=i+1;l<n;l++) if(related(i,l)){ int a=i,b=l; while(par[a]!=a)a=par[a]; while(par[b]!=b)b=par[b]; if(a!=b){par[a]=b;c--;} } return c; }
long long leaves=0,out=0;
void rec(int m,int j,ll left){
  if(left<0) return;
  if(m==n){ leaves++; if(!conn()) return; ll h,g; if(!block(n,h,g)) return; if(g!=1) return;
     if(nclasses()<2) return; out++; printf("%lld %lld",k,h); for(int a=0;a<n;a++)for(int b=0;b<n;b++) printf(" %lld",T[a][b]); puts(""); return; }
  if(j<m){ for(ll t=0;2*t*t<=left&&t*t<=2*k*k;t++) for(int s=1;s>=-1;s-=2){ if(!t&&s<0)continue; T[m][j]=T[j][m]=s*t; rec(m,j+1,left-2*t*t);} return; }
  for(ll d=-k;d<=k;d++){ if(d*d>left)continue; T[m][m]=d; ll h,g; if(block(m+1,h,g)) rec(m+1,0,left-d*d);} }
int main(int c,char**v){ n=atoi(v[1]);cap=atoll(v[2]);
  for(k=1;k*k+2*(n-1)<=cap;k++){ kp[0]=1; for(int i=1;i<12;i++)kp[i]=kp[i-1]*k; rec(0,0,cap-k*k); fprintf(stderr,"k=%lld leaves=%lld out=%lld\n",k,leaves,out); fflush(stdout);} }
