// B2=8, B3=6, B4=6 を固定し、(B1°, C) ごとに T013・T014 のいる値の極小（0 = 不要）を出す。三つ組は間に送り手なしの弱い形。
// B2・B3 は間なし・x−1∉S。B4 は間なしで、x−1∉S を足した形（L=1）と足さない形（L=0）
#include "pack.hpp"
int main(){ for(int L=0;L<2;L++) for(int b1=8;b1<=10;b1++) for(int c=13;c<=17;c++){ 
  auto ok=[&](int t3,int t4){ vector<Ineq> G{{0,0,5,3},{1,2,6,b1},{2,5,7,8},{4,11,8,6},{8,L?23u:7u,9,6},{3,0,7,c}}; if(t3)G.push_back({6,1,8,t3}); if(t4)G.push_back({12,3,9,t4}); return closure(G,2,6).ok; };
  printf("B4 %s  B1=%2d C=%d : ",L?"x-1∉S":"      ",b1,c); if(!ok(29,15)){ puts("データの最小まで上げても通らない"); continue; }
  int prev=99; for(int t4=0;t4<=15;t4++){ if(prev==0) break; int lo=0,hi=30; if(!ok(29,t4)) continue; while(lo<hi){int m=(lo+hi)/2; if(ok(m,t4))hi=m; else lo=m+1;} if(lo<prev){ printf("(T013≥%d, T014≥%d) ",lo,t4); prev=lo; } } puts(""); fflush(stdout);} }
