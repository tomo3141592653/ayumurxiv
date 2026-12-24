// 上限の箱の中で、帰着が通る値の組の極小元を全部出す。帰着は値について単調なので、通る組は上に閉じている。
// 引数: 上限8つ（0 = その不等式を使わない）。s は 2 と 3 のどちらでも同じ集合になるかも見る
#include "pack.hpp"
int main(int c,char**a){ array<int,8> U; for(int i=0;i<8;i++) U[i]=atoi(a[i+1]);
  map<array<int,8>,bool> memo; long calls=0;
  vector<array<int,8>> okv, ngv;
  auto leq=[](const array<int,8>&x,const array<int,8>&y){ for(int i=0;i<8;i++) if(x[i]>y[i]) return false; return true; };
  auto ok=[&](const array<int,8>&v){ for(auto&o:okv) if(leq(o,v)) return true; for(auto&n:ngv) if(leq(v,n)) return false;
     calls++; bool r=closure(fam(v),2,4).ok; if(r){ okv.push_back(v);} else ngv.push_back(v); return r; };
  if(!ok(U)){ puts("box top NG"); auto r=closure(fam(U),2,4,true); printf("S={"); for(int x:r.S)printf("%d ",x); puts("}"); return 0; }
  // 極小元の列挙: 通る組から1つずつ下げていく深さ優先
  set<array<int,8>> seen, mins; vector<array<int,8>> stk{U}; seen.insert(U);
  while(!stk.empty()){ auto v=stk.back(); stk.pop_back(); bool any=false; for(int i=0;i<8;i++) if(v[i]>0){ auto w=v; w[i]--; if(ok(w)){ any=true; if(seen.insert(w).second) stk.push_back(w);} } if(!any) mins.insert(v); }
  printf("closures=%ld feasible=%zu minimal=%zu  (S B1o B2 B3 B4 C T013 T014)\n",calls,seen.size(),mins.size());
  for(auto&m:mins){ for(int x:m)printf("%3d",x); puts(""); } }
