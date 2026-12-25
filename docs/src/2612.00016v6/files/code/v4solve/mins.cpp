// 新しい組の必要性: どれを外せるか、(a)(b)(C)(B_2L)(三連) の要る値の極小。min = その1本だけ動かしたときの下限
#include "pack.hpp"
typedef array<int,10> A; const char*nm[]={"S","B1","B2","B2L","B3","B4","C","a","b","c1"};
bool ok(const A&v){ vector<Ineq> G; Ineq I[]={{0,0,5,0},{1,2,6,0},{2,5,7,0},{6,1,7,0},{4,11,8,0},{8,7,9,0},{3,0,7,0},{1|4,2,6,0},{1|8,6,6,0},{3,0,6,0}}; for(int i=0;i<10;i++)if(v[i]){Ineq x=I[i];x.v=v[i];G.push_back(x);} return closure(G,2,6).ok; }
int main(){ for(A v: {A{3,8,8,8,6,6,15,10,9,0},A{3,8,8,8,6,6,14,10,9,12},A{3,8,8,8,6,6,0,10,9,16}}){ printf("組"); for(int i=0;i<10;i++)printf(" %s%d",nm[i],v[i]); printf(" : %s\n",ok(v)?"成り立つ":"破れる"); if(!ok(v))continue;
  for(int i=0;i<10;i++)if(v[i]){ int lo=v[i]; A w=v; while(lo>0){w[i]=lo-1; if(!ok(w))break; lo--;} printf("  %s は %d まで下げられる%s\n",nm[i],lo,lo?"":"（不要）"); } fflush(stdout);} 
  puts("(C)=14 で、三連 c1 と (a,b) の極小"); for(int c1=9;c1<=16;c1++)for(int a=8;a<=11;a++)for(int b=8;b<=13;b++){A v{3,8,8,8,6,6,14,a,b,c1}; if(ok(v)){printf(" c1=%d a=%d b=%d\n",c1,a,b);break;}} }
