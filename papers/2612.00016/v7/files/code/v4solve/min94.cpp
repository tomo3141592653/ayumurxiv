// θ1 = num/den での極小な値の組。順番を変えて、下げられるだけ下げる。値の順: s b1 b2 b3 b4 c b2L t013 t014（弱い形、B4 は間なしだけ）
#include "pack.hpp"
int main(int n,char**a){ int T=atoi(a[1]),D=atoi(a[2]); typedef array<int,9> V; const V U{3,10,9,7,9,17,28,29,15};
 auto ok=[&](const V&v){ vector<Ineq> G; auto A=[&](unsigned x,unsigned y,int l,int t){if(t)G.push_back({x,y,l,t*D});};
  A(0,0,5,v[0]);A(1,2,6,v[1]);A(2,5,7,v[2]);A(4,11,8,v[3]);A(8,7,9,v[4]);A(3,0,7,v[5]);A(6,1,7,v[6]);A(6,1,8,v[7]);A(12,3,9,v[8]); return closure(G,T,5).ok; };
 vector<vector<int>> O={{8,7,6,5,1,4,3,2,0},{6,8,7,5,1,4,3,2,0},{7,6,8,1,5,4,3,2,0},{1,5,6,8,7,4,3,2,0}}; set<V> out;
 for(auto&o:O){ V v=U; for(int k:o){ int lo=0,hi=v[k]; while(lo<hi){int m=(lo+hi)/2; V w=v; w[k]=m; if(ok(w))hi=m; else lo=m+1;} v[k]=lo; } out.insert(v); }
 printf("θ1=%d/%d  (S B1 B2 B3 B4 C | B2 with x-1 | T013 T014)\n",T,D); for(auto&v:out){ for(int x:v)printf("%3d",x); puts(""); } }
