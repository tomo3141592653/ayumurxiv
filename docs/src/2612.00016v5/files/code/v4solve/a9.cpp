// a を x−4 で分ける: a1 = x−2, x−4 ∈ S（x−1∉S）は 9（語で確定）。a0 = x−2 ∈ S, x−4 ∉ S。g_e: x−4,x−2,x,x+1 ∈ S で [x−e, x] ≥ t を足す。(C)=c, 四連 f, b
#include "pack.hpp"
typedef vector<Ineq> V; V B(int c,int a1,int a0,int b,int f){V G{{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{1|4|16,2,6,a1},{1|4,2|16,6,a0},{1|8,6,6,b},{7,0,6,f}}; if(c)G.push_back({3,0,7,c}); return G;}
int main(){ for(int c:{14,15,17})for(int b:{9,12,17})for(int f:{12,31})for(int a0:{10,16}){Res r=closure(B(c,9,a0,b,f),2,6,true); printf("C%d a1=9 a0=%d b%d f%d: %s",c,a0,b,f,r.ok?"成り立つ":"破れる S={"); if(!r.ok){for(int x:r.S)printf("%d ",x);printf("}");} puts("");}
  puts("== 長い区間を足す（C14 a0=10 b9 f12）"); for(int e=6;e<=9;e++){ int t=9; for(;t<=40;t++){V G=B(14,9,10,9,12);G.push_back({1|4|16,2,e+1,t}); if(closure(G,2,6).ok)break;} printf("[x-%d,x] ≥ %d%s\n",e,t,t>40?"（40 でも足りない）":""); }
  // ほかの足し方: B2L、B3、B2 を上げる
  for(int l:{8,9,10,11,12}){V G=B(14,9,10,9,12);G[3].v=l; printf("B2L=%d: %d\n",l,closure(G,2,6).ok);} {V G=B(14,9,10,9,12);G[2].v=9;printf("B2=9: %d\n",closure(G,2,6).ok);} {V G=B(14,9,10,9,12);G[4].v=7;printf("B3=7: %d\n",closure(G,2,6).ok);} {V G=B(14,9,10,9,12);G[5].v=7;printf("B4=7: %d\n",closure(G,2,6).ok);} }
