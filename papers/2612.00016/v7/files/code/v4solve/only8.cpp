// (B_1°)=8 だけ（x−4 で分けない）。(T_014)=12 か 15 を残して (T_013) を外すのに要る (B_2L)
#include "pack.hpp"
int main(){ struct R{int b2,b3,b4;}; for(R r:{R{8,6,6},R{9,7,9}}) for(int t4:{10,12,15}) for(int c:{14,15,16,17}){ auto ok=[&](int l){return closure({{0,0,5,3},{1,2,6,8},{2,5,7,r.b2},{4,11,8,r.b3},{8,7,9,r.b4},{3,0,7,c},{6,1,7,l},{12,3,9,t4}},2,6).ok;}; int lo=1,hi=28; printf("B2 %d B3 %d B4 %d C=%d T014=%d : ",r.b2,r.b3,r.b4,c,t4); if(!ok(hi)){puts("B2L 28 でも通らない");continue;} while(lo<hi){int m=(lo+hi)/2; if(ok(m))hi=m; else lo=m+1;} printf("B2L ≥ %d\n",lo);} }
