// Independent check of full_enum: no symmetry reduction, no connected ordering, no minor recursion.
// Lists ALL symmetric integer T (n x n) with |k det S[I,I]| <= k, H^2 = |sum_I i^|I| k det S[I,I]|^2 <= cap
// (S = T/k), connected, and #{x mod k : xT = 0 mod k} = k^(n-1) (the primitive lattice has |minor| k on e_1..e_n).
// Pruning: the same two conditions on leading blocks (H^2 of a leading block, k fixed, is a partial sum)
// and divisibility of the 2 x 2 minors of T by k.
// Output: counts "H2 k number". usage: ./brute n cap [kmin]
#include <cstdio>
#include <cstdlib>
#include <map>
#include <utility>
#include <cmath>
typedef long long ll; typedef __int128 LL;
int n; ll cap,k; ll T[8][8]; std::map<std::pair<ll,ll>,ll> cnt; ll kp[10];
ll det(int mask){ int id[8],m=0; for(int i=0;i<n;i++) if(mask>>i&1) id[m++]=i; if(!m) return 1; LL a[8][8]; int s=1; LL pr=1;
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)a[i][j]=T[id[i]][id[j]];
  for(int c=0;c<m-1;c++){ int p=c; while(p<m&&a[p][c]==0)p++; if(p==m) return 0; if(p!=c){ for(int j=0;j<m;j++) std::swap(a[p][j],a[c][j]); s=-s; }
    for(int i=c+1;i<m;i++)for(int j=c+1;j<m;j++) a[i][j]=(a[i][j]*a[c][c]-a[i][c]*a[c][j])/pr; pr=a[c][c]; }
  return (ll)(s*a[m-1][m-1]); }
ll Re[9],Im[9]; // k^m-free partial sums, scaled by k^(m-1)
bool block(int m,ll&h2){ // principal minors on first m indices, all scaled by K=k^(m-1)
  ll K=kp[m-1]; LL re=0,im=0;
  for(int I=0;I<(1<<m);I++){ int s=__builtin_popcount(I); ll d=det(I); LL v; // k*det/k^s * K = d*k^(m-s)
    v=(LL)d*kp[m-s]; if(v>(LL)K*k||-v>(LL)K*k) return false;
    switch(s&3){case 0:re+=v;break;case 1:im+=v;break;case 2:re-=v;break;case 3:im-=v;} }
  LL t=re*re+im*im; if(t>(LL)cap*K*K) return false; if(t%((LL)K*K)==0) h2=(ll)(t/((LL)K*K)); else h2=-1; return true; }
bool conn(){ int seen=1,ch=1; while(ch){ch=0; for(int i=0;i<n;i++)if(seen>>i&1)for(int j=0;j<n;j++)if(T[i][j]&&!(seen>>j&1)){seen|=1<<j;ch=1;}} return seen==(1<<n)-1; }
bool index_ok(){ if(k==1) return true; ll tot=kp[n],c=0; for(ll x=0;x<tot;x++){ ll y=x; int v[8]; for(int i=0;i<n;i++){v[i]=y%k;y/=k;}
    bool z=true; for(int j=0;j<n&&z;j++){ ll s=0; for(int i=0;i<n;i++)s+=v[i]*T[i][j]; z=s%k==0; } c+=z; } return c==kp[n-1]; }
bool two(int m,int j){ for(int i=0;i<m;i++)for(int q=0;q<j;q++) if((T[i][q]*T[m][j]-T[i][j]*T[m][q])%k) return false; return true; } // 2x2 minors of T divisible by k
void rec(int m,int j,ll left){ // fill T[m][0..j-1], diagonal last
  if(left<0) return;
  if(m==n){ ll h; block(n,h); if(h>0&&conn()&&index_ok()) cnt[{h,k}]++; return; }
  if(j<m){ for(ll t=0;2*t*t<=left&&t*t<=2*k*k;t++) for(int s=1;s>=-1;s-=2){ if(!t&&s<0)continue; T[m][j]=T[j][m]=s*t; if(two(m,j)) rec(m,j+1,left-2*t*t);} return; }
  for(ll d=-k;d<=k;d++){ if(d*d>left)continue; T[m][m]=d; ll h; if(two(m,m)&&block(m+1,h)) rec(m+1,0,left-d*d);} }
int main(int c,char**v){ n=atoi(v[1]);cap=atoll(v[2]); for(k=c>3?atoi(v[3]):1;k*k+2*(n-1)<=cap;k++){ kp[0]=1; for(int i=1;i<10;i++)kp[i]=kp[i-1]*k; rec(0,0,cap-k*k);
   for(auto&x:cnt) if(x.first.second==k) printf("%lld %lld %lld\n",x.first.first,k,x.second); fflush(stdout);} }
