// 弱い形での極小な値の組。S: 無条件 3。B1: x−1∉S。B2: x+1∉S（と noL なら x−1∉S）。B3・B4: 間なし、x−1∉S。C: 無条件。T013・T014 無し
// 引数: 上限 b1 b2 b3 b4 c, noL（B2 に x−1∉S を足すか）, t（>0 なら x−1,x,x+2∈S の (B_2) の値、間なし）
#include "pack.hpp"
typedef array<int,6> V;
int main(int n,char**a){ V U; for(int i=0;i<5;i++)U[i]=atoi(a[i+1]); bool noL=atoi(a[6]); U[5]=n>7?atoi(a[7]):0; int K=6;
 auto F=[&](const V&v){ vector<Ineq> G{{0,0,5,3}}; if(v[0])G.push_back({1,2,6,v[0]}); if(v[1])G.push_back({2,noL?(1u|4u):1u,7,v[1]}); if(v[2])G.push_back({4,1|2|8,8,v[2]}); if(v[3])G.push_back({8,1|2|4|16,9,v[3]}); if(v[4])G.push_back({3,0,7,v[4]}); if(v[5])G.push_back({6,1,7,v[5]}); return G; };
 vector<V> ok,ng; auto leq=[](const V&x,const V&y){for(int i=0;i<6;i++)if(x[i]>y[i])return false;return true;};
 auto f=[&](const V&v){ for(auto&o:ok)if(leq(o,v))return true; for(auto&o:ng)if(leq(v,o))return false; bool r=closure(F(v),2,K).ok; (r?ok:ng).push_back(v); return r; };
 if(!f(U)){ auto r=closure(F(U),2,K,true); printf("box top NG S={"); for(int x:r.S)printf("%d ",x); puts("}"); return 0; }
 set<V> seen{U},mins; vector<V> st{U}; while(!st.empty()){ V v=st.back(); st.pop_back(); bool any=false; for(int i=0;i<6;i++)if(v[i]>0){V w=v; w[i]--; if(f(w)){any=true; if(seen.insert(w).second)st.push_back(w);}} if(!any)mins.insert(v);} 
 printf("minimal=%zu (B1 B2 B3 B4 C | B2 with x-1 in S)\n",mins.size()); for(auto&m:mins){for(int x:m)printf("%3d",x);puts("");} }
