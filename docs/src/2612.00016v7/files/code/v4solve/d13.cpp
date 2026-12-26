// (C) なし、(B_1^{−1}) = 13 で足りるか。ほかを語の最小まで上げる・四連や五連のときだけ高くする・区間を1つ延ばす形を足す
#include "pack.hpp"
typedef vector<Ineq> V; void show(string n,V G){ Res r=closure(G,2,6,true); printf("%s: %s 状態 %ld",n.c_str(),r.ok?"成り立つ":"破れる",r.states); if(!r.ok){printf(" 差 %d S={",r.dem);for(int x:r.S)printf("%d ",x);printf("}");} puts(""); }
V base(int c1,int a,int b){ return {{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{1|4,2,6,a},{1|8,6,6,b},{3,0,6,c1}}; }
int main(){ show("c1=13 a10 b9",base(13,10,9)); show("c1=13 a16 b17",base(13,16,17));
  { V G=base(13,16,17); G[2].v=9;G[3].v=28;G[4].v=7;G[5].v=9; show("c1=13 ほか全部語の最小",G); G.push_back({6,1,8,29});G.push_back({12,3,9,15}); show("  さらに T013 29 T014 15",G);}
  for(int c1=12;c1<=13;c1++){
    for(int v=13;v<=20;v++){ V G=base(c1,10,9); G.push_back({7,0,6,v}); if(closure(G,2,6).ok){printf("c1=%d、四連(x−2,x−1,x,x+1) [x−5,x] ≥ %d で足りる\n",c1,v);break;} if(v==20){ printf("c1=%d 四連: ",c1); show("20 でも",G);} }
    for(int v=13;v<=20;v++){ V G=base(c1,10,9); G.push_back({3,4,6,v}); if(closure(G,2,6).ok){printf("c1=%d、三連で x−2∉S なら [x−5,x] ≥ %d で足りる\n",c1,v);break;} if(v==20){ printf("c1=%d 三連の下端: ",c1); show("20 でも",G);} }
    for(int c=13;c<=17;c++){ V G=base(c1,10,9); G.push_back({3,0,7,c}); if(closure(G,2,6).ok){printf("c1=%d、(C) ≥ %d で足りる\n",c1,c);break;} }
    for(int v=13;v<=17;v++){ V G=base(c1,10,9); G.push_back({3,4,7,v}); if(closure(G,2,6).ok){printf("c1=%d、(C) を x−1∉S に限って ≥ %d で足りる\n",c1,v);break;} if(v==17){ printf("c1=%d (C) x−1∉S: ",c1); show("17 でも",G);} }
    for(int v=13;v<=17;v++){ V G=base(c1,10,9); G.push_back({7,0,7,v}); if(closure(G,2,6).ok){printf("c1=%d、(C) を x−1∈S に限って ≥ %d で足りる\n",c1,v);break;} if(v==17){ printf("c1=%d (C) x−1∈S: ",c1); show("17 でも",G);} } } }
