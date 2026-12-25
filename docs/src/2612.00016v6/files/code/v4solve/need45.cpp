// (T_045)_e: x−4, x, x+1 ∈ S、x−1,x−2,x−3 ∉ S なら [x−e, x] の和 ≥ t。e ごとに要る t の極小。(B_1°)=8 はいつでも、x−4 ∉ S なら b1n。T013・T014 なし。
// F45=1: 8 で足りない例外を「間に送り手なし」に限る（x−2 か x−3 ∈ S なら b1n を使える形も足す）
#include "pack.hpp"
int main(){ for(int ex:{0,1}) for(int l:{0,8}) for(int bn:{9,10,11}) for(int c:{14,15,16,17}) { printf("例外%s B2L=%d B1n=%d C=%d :",ex?"を狭く":"は x-4∈S 全部",l,bn,c);
  for(int e=5;e<=9;e++){ auto ok=[&](int t){ vector<Ineq> G{{0,0,5,3},{1,2,6,8},{2,5,7,8},{4,11,8,6},{8,7,9,6},{3,0,7,c},{1,2|16,6,bn}}; if(ex){G.push_back({1|4,2,6,bn});G.push_back({1|8,2,6,bn});} if(l)G.push_back({6,1,7,l}); G.push_back({1|16,2|4|8,e+1,t}); return closure(G,2,6).ok; };
    int lo=8,hi=30; if(!ok(hi)){printf(" e=%d ×",e);continue;} while(lo<hi){int m=(lo+hi)/2; if(ok(m))hi=m; else lo=m+1;} printf(" e=%d:%d",e,lo);} puts(""); fflush(stdout);} }
