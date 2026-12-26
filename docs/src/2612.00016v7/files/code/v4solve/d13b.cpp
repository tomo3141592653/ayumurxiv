// (C) なし。三連の下端 (x−2∉S) の値 e、四連 (x−2∈S) の値 f、(a,b) の極小。証明ずみの6本は固定。引数 e
#include "pack.hpp"
int main(int ac,char**av){ int e=atoi(av[1]); vector<array<int,3>> mn; auto ok=[&](int f,int a,int b){return closure({{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{1|4,2,6,a},{1|8,6,6,b},{3,4,6,e},{7,0,6,f}},2,6).ok;};
  printf("e=%d: ",e); if(!ok(31,16,17)){puts("語の最小まで上げても足りない");return 0;}
  for(int s=0;s<30;s++)for(int f=e;f<=e+6;f++)for(int a=10;a<=16;a++){int b=9+s-(f-e)-(a-10); if(b<9||b>17)continue; bool d=false; for(auto&m:mn)if(m[0]<=f&&m[1]<=a&&m[2]<=b)d=true; if(!d&&ok(f,a,b))mn.push_back({f,a,b});}
  for(auto&m:mn)printf("(四連%d a%d b%d) ",m[0],m[1],m[2]); puts(""); }
