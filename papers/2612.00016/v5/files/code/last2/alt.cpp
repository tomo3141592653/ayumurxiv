// (B_1^{−3}) ≥ 9（b1 系の探索器で示した1本）を、区間を1つ延ばした形 [x−6, x] ≥ t に替えても閉じるか
#include "../v4solve/pack.hpp"
typedef vector<Ineq> V;
int main(){ for(int e=6;e<=8;e++)for(int t=9;t<=30;t++){ V G{{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{3,0,7,14},{7,0,6,12},{5,2,6,9},{5,2,7,11},{9,6,e+1,t}}; Res r=closure(G,2,6); if(r.ok){printf("[x-%d,x] ≥ %d で成り立つ 状態 %ld\n",e,t,r.states);break;} if(t==30)printf("[x-%d,x] は 30 でも足りない\n",e); } }
