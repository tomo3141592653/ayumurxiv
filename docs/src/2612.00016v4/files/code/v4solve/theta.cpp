// 弱い形の族で、M(S) ≥ θ|S| が全部の S で成り立つ θ の上限を二分で挟む（分母 den の有理数）。引数: b1 b2 b3 b4 c [b2L t013 t014]
#include "pack.hpp"
int main(int n,char**a){ int v[8]={0}; for(int i=1;i<n&&i<9;i++)v[i-1]=atoi(a[i]);
 auto F=[&](int D){ vector<Ineq> G{{0,0,5,3*D}}; auto A=[&](unsigned x,unsigned y,int l,int t){if(t)G.push_back({x,y,l,t*D});};
  A(1,2,6,v[0]);A(2,5,7,v[1]);A(4,11,8,v[2]);A(8,7,9,v[3]);A(3,0,7,v[4]);A(6,1,7,v[5]);A(6,1,8,v[6]);A(12,3,9,v[7]); return G; };
 int bn=0,bd=1; vector<int> S; string wit; for(int D:{1,2,3,4,5,6,7,8,9,10,11,12}){ for(int t=(long)bn*D/bd+1;t<=3*D;t++){ auto r=closure(F(D),t,6,true,4000000); if(r.states<0){printf("den %d theta %d/%d 状態が多すぎ\n",D,t,D);break;} if(!r.ok){ printf("  NG at %d/%d: S={",t,D); for(int x:r.S)printf("%d ",x); puts("}"); break; } if((long)t*bd>(long)bn*D){bn=t;bd=D;} } }
 printf("最大（分母 ≤12）θ1 = %d/%d = %.4f\n",bn,bd,(double)bn/bd); }
