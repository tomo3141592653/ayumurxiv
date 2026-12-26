// Complete list, up to symmetry, of the indecomposable primitive Lagrangians L of (Z^2)^n with H(L)^2 <= cap.
// See Lemma 6.1 of the paper for the proof that nothing is missed.
//   L = primitive lattice of the row space of (I S), S = T/k, T symmetric integer matrix,
//   k = largest |transversal minor| of L = |minor on e_1..e_n| after a choice of frames.
//   Every maximal minor of L is +- k det S[I,J].
// Conditions tested on every principal block (all are hereditary):
//   (1) k det S[I,J] is an integer   (2) |k det S[I,I]| <= k   (3) k^2 sum_{I,J} det(S[I,J])^2 <= cap
//   (4) graph of S connected (blocks are grown along a connected ordering)
// Exact integer arithmetic. Output lines: k H2 T(row major), one matrix per class under signed
// permutations and T -> -T; only those with gcd of all maximal minors 1.
// Version 2 (order7): same search, with pruning by the 2x2 minors of the new row while it is filled in.
// g++ -O3 -std=c++17 -o full_enum2 full_enum2.cpp ; ./full_enum2 n cap > classes.txt
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <map>
#include <algorithm>
#include <numeric>
#include <cmath>
using namespace std;
typedef long long ll; typedef vector<signed char> Mat; // lower triangle row by row
static int N; static ll cap, K;
static inline int at(int i,int j){ return i>=j? i*(i+1)/2+j : j*(j+1)/2+i; }
static vector<vector<int>> bySize[10]; // masks of size s within m bits
// all k*det S[I,J]; returns false if (1),(2) or (3) fails. h2 = sum of squares, g = gcd of minors
static vector<ll> M; 
static bool test(const Mat&T,int m,ll&h2,ll&g){
  int F=1<<m; if((int)M.size()<F*F) M.assign(F*F,0);
  M[0]=K; h2=K*K; g=K;
  for(int s=1;s<=m;s++) for(int I:bySize[m][s]){
    int r=31-__builtin_clz(I), I2=I^(1<<r);           // expand along the last row r of I
    for(int J:bySize[m][s]){
      ll d=0; int pos=0;                               // k*det = sum +- T_rj * (k det[I2,J2]) / k
      for(int j=0;j<m;j++) if(J>>j&1){ ll t=T[at(r,j)]; if(t){ ll x=t*M[I2*F+(J^(1<<j))]; d+= ((s-1+pos)&1)?-x:x; } pos++; }
      if(d%K) return false; d/=K;
      if(I==J && llabs(d)>K) return false;
      M[I*F+J]=d; h2+=d*d; if(h2>cap) return false; g=__gcd(g,llabs(d));
    }}
  return true;
}
// canonical form under signed permutations and T->-T. Vertices are placed one at a time and the
// lexicographically smallest lower triangle is kept (branch and bound), signs chosen greedily over both values.
static Mat best; static bool have;
static void rec(const Mat&T,int m,int p,int*perm,int*sg,unsigned used,Mat&cur,int cmp,int neg){
  if(p==m){ if(!have||cmp<0){best=cur;have=true;} return; }
  int off=p*(p+1)/2;
  for(int v=0;v<m;v++) if(!(used>>v&1)) for(int s=1;s>=-1;s-=2){
    if(p==0&&s<0) break;
    for(int q=0;q<p;q++) cur[off+q]=neg*s*sg[q]*T[at(v,perm[q])];
    cur[off+p]=neg*T[at(v,v)];
    int c=0;
    // compare with the current best on the whole prefix (best may have changed)
    if(have){ c=0; for(int q=0;q<off+p+1&&!c;q++) c= cur[q]<best[q]?-1: cur[q]>best[q]?1:0; if(c>0) continue; }
    perm[p]=v; sg[p]=s; rec(T,m,p+1,perm,sg,used|1u<<v,cur,c,neg);
  }
}
static Mat canon(const Mat&T,int m){ Mat cur(T.size()); int p[10],s[10]; have=false;
  rec(T,m,0,p,s,0,cur,0,1); rec(T,m,0,p,s,0,cur,0,-1); return best; }
static set<Mat> nxt; static ll tried;
static void extend(Mat&T,int m,int j,ll left){ // choose T[m][j]; left = cap - (part of H^2 already forced)
  if(j==m){ bool nz=false; for(int q=0;q<m;q++) nz|=T[at(m,q)]!=0; if(!nz) return;
    for(ll d=-K;d<=K;d++){ if(d*d>left) continue; T[at(m,m)]=d; tried++; ll h,g; if(test(T,m+1,h,g)) nxt.insert(canon(T,m+1)); }
    return; }
  for(ll t=0;2*t*t<=left && t*t<=2*K*K;t++) for(int s=1;s>=-1;s-=2){ if(!t&&s<0) continue;
    ll v=s*t; T[at(m,j)]=v; ll l2=left-2*t*t; bool ok=true;
    // the 2x2 minors on rows {a,m}, columns {i,j} (a<m, i<j): k det S[I,J] = (T_ai T_mj - T_aj T_mi)/k must be an
    // integer; with its transpose it adds 2 (.)^2 to H^2. These pairs (I,J) are distinct from each other and from
    // everything inside the block, so the bound stays a lower bound of H^2.
    for(int a=0;a<m&&ok;a++) for(int i=0;i<j;i++){ ll d=(ll)T[at(a,i)]*v-(ll)T[at(a,j)]*T[at(m,i)];
      if(d%K){ok=false;break;} d/=K; l2-=2*d*d; if(l2<0){ok=false;break;} }
    if(ok) extend(T,m,j+1,l2); }
}
int main(int c,char**v){ N=atoi(v[1]); cap=atoll(v[2]); int kmin=c>3?atoi(v[3]):1,kmax=c>4?atoi(v[4]):1000;
  for(int m=0;m<10;m++){ bySize[m].resize(m+1); for(int I=0;I<(1<<m)&&m<9;I++) bySize[m][__builtin_popcount(I)].push_back(I); }
  for(K=kmin;K<=kmax && K*K+2*(N-1)<=cap;K++){
    set<Mat> cur; for(ll d=-K;d<=K;d++){ Mat T(1,d); ll h,g; if(test(T,1,h,g)) cur.insert(canon(T,1)); }
    for(int m=1;m<N;m++){ nxt.clear(); tried=0;
      for(const Mat&B:cur){ Mat T=B; T.resize((m+1)*(m+2)/2); ll hb,gb; Mat Bc=B; test(Bc,m,hb,gb); ll f=cap-hb; // H^2 of the block (a sub-sum of H^2)
        if(f>=0) extend(T,m,0,f); }
      cur.swap(nxt); fprintf(stderr,"k=%lld size %d: %zu classes (%lld candidates)\n",K,m+1,cur.size(),tried); }
    for(const Mat&T:cur){ ll h,g; test(T,N,h,g); if(g!=1) continue; printf("%lld %lld",K,h); for(int i=0;i<N;i++)for(int j=0;j<N;j++) printf(" %d",T[at(i,j)]); puts(""); }
    fflush(stdout);
  }
}
