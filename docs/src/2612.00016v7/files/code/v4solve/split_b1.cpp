// 12/22 夜: (B_1°)=8 は動かさず、x−4 ∉ S のときだけ値 b1n を使う組。(T_013)・(T_014) は初めは使わない。
// 値: (S)3 (B_1°)8 (B_2)8 (B_3)6 (B_4)6（B2・B3 は弱い形、B4 は L4=0: x−1 を問わない、1: 問う）
#include "pack.hpp"
typedef vector<Ineq> V;
// ビット i−1 は p−i。x=p−1 が (B_1°): x−1=p−2（ビット1=2）、x−4=p−5（ビット4=16）
V base(int b1n,int c,int l,int t45,int t3,int t4,int b2,int L4){ V G{{0,0,5,3},{1,2,6,8},{2,5,7,b2},{4,11,8,6},{8,L4?23u:7u,9,6},{3,0,7,c}};
  if(b1n)G.push_back({1,2|16,6,b1n}); if(l)G.push_back({6,1,7,l}); if(t45)G.push_back({1|16,2,10,t45}); if(t3)G.push_back({6,1,8,t3}); if(t4)G.push_back({12,3,9,t4}); return G; }
void show(const char*n,const V&G){ Res r=closure(G,2,6,true); printf("%s : %s 状態 %ld 最小 %d",n,r.ok?"成り立つ":"破れる",r.states,r.M); if(!r.ok){printf(" 差 %d S={",r.dem); for(int x:r.S)printf("%d ",x); printf("}");} puts(""); fflush(stdout); }
int main(){ char b[300];
  puts("== (B_1°) は 8 だけ。ほかをデータの最小まで上げる"); 
  for(int t3:{0,29}) for(int t4:{0,15}) for(int l:{0,8,28}){ V G{{0,0,5,3},{1,2,6,8},{2,5,7,9},{4,11,8,7},{8,7,9,9},{3,0,7,17}}; if(l)G.push_back({6,1,7,l}); if(t3)G.push_back({6,1,8,t3}); if(t4)G.push_back({12,3,9,t4}); sprintf(b,"B2 9 B3 7 B4 9 C17 B2L%d T013 %d T014 %d",l,t3,t4); show(b,G);} 
  puts("== x−4 で分ける（B2 8 B3 6 B4 6）");
  for(int L4:{0,1}) for(int bn:{9,10,11}) for(int l:{0,8}) for(int t45:{0,12,26}) for(int c:{14,15,16,17}){ sprintf(b,"B4%s B1(x-4∉S)=%d B2L=%d T045=%d C=%d",L4?"弱":"",bn,l,t45,c); show(b,base(bn,c,l,t45,0,0,8,L4)); } }
