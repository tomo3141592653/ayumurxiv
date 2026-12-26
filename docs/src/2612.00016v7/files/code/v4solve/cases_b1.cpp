// (B_1°) を x−1 の下の一番近い送り手で分ける: a: x−2∈S / b: x−3∈S, x−2∉S / e: x−4∈S, x−2,x−3∉S（例外、語で 8） / d: x−2,x−3,x−4∉S
// ほかは証明ずみの (S)3 (B_2)8弱 (B_3)6 (B_4)6 (B_2L)8、と (C)c。T013・T014 なし。(a,b,e,d) の極小の組をすべて出す。語の最小: a16 b17 e8 d11
#include "pack.hpp"
int main(int argc,char**argv){ int c=atoi(argv[1]), l=atoi(argv[2]), c1=argc>3?atoi(argv[3]):0; // c1: x−1,x,x+1∈S で [x−5,x] の値（0 は使わない）
  auto ok=[&](array<int,4> v){ vector<Ineq> G{{0,0,5,3},{1,2,6,8},{2,5,7,8},{4,11,8,6},{8,7,9,6},{3,0,7,c},{1|4,2,6,v[0]},{1|8,2|4,6,v[1]},{1|16,2|4|8,6,v[2]},{1,2|4|8|16,6,v[3]}}; if(l)G.push_back({6,1,7,l}); if(c1)G.push_back({3,0,6,c1}); return closure(G,2,6).ok; };
  printf("C=%d B2L=%d 三連の短い区間=%d: ",c,l,c1); if(!ok({16,17,8,11})){ Res r=closure({{0,0,5,3},{1,2,6,8},{2,5,7,8},{4,11,8,6},{8,7,9,6},{3,0,7,c},{6,1,7,max(l,1)},{3,0,6,max(c1,1)},{1|4,2,6,16},{1|8,6,6,17},{1,30,6,11}},2,6,true); printf("語の最小まで上げても破れる S={");for(int x:r.S)printf("%d ",x);puts("}");return 0;}
  vector<array<int,4>> mn; for(int s=0;s<=20;s++) for(int a=8;a<=16;a++) for(int b=8;b<=17;b++){ int d=8+s-(a-8)-(b-8); if(d<8||d>11) continue; array<int,4> v{a,b,8,d}; bool dom=false; for(auto&m:mn) if(m[0]<=a&&m[1]<=b&&m[3]<=d) dom=true; if(!dom&&ok(v)) mn.push_back(v); }
  for(auto&m:mn) printf("(a%d b%d d%d) ",m[0],m[1],m[3]); puts(""); }
