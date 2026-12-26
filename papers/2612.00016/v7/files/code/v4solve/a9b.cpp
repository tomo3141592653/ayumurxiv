// a は x−4 によらず 9（語で最良）。(C)=14 で、足し算の道を比べる: (1) b と f を上げる (2) quad = x−4,x−2,x,x+1 ∈ S の [x−e,x] ≥ t、そのとき a0（x−4∉S）の要る値も
#include "pack.hpp"
typedef vector<Ineq> V; V B(int c,int a1,int a0,int b,int f){V G{{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{1|4|16,2,6,a1},{1|4,2|16,6,a0},{1|8,6,6,b},{7,0,6,f}}; if(c)G.push_back({3,0,7,c}); return G;}
int main(){ for(int c=14;c<=15;c++)for(int a0:{9,10,11,12}){printf("C%d a1=9 a0=%d:",c,a0);int last=99;for(int f=12;f<=20;f++)for(int b=9;b<=17;b++)if(closure(B(c,9,a0,b,f),2,6).ok){if(b<last){printf(" (f%d b%d)",f,b);last=b;}break;}puts("");}
 for(int a0:{9,10})for(int e=6;e<=9;e++)for(int f:{12}){ int t=9;for(;t<=40;t++){V G=B(14,9,a0,9,f);G.push_back({1|4|16,2,e+1,t});if(closure(G,2,6).ok)break;} printf("a0=%d f%d b9 quad[x-%d,x] ≥ %d%s\n",a0,f,e,t,t>40?" ×":"");}
 for(int e=6;e<=9;e++){ int t=9;for(;t<=40;t++){V G=B(14,9,9,9,12);G.push_back({1|4,2,e+1,t});if(closure(G,2,6).ok)break;} printf("a0=9: x−2∈S 全部で [x-%d,x] ≥ %d%s\n",e,t,t>40?" ×":"");} }
