#include "pack.hpp"
const char*N[8]={"S","B1o","B2","B3","B4","C","T013","T014"};
void show(string n, array<int,8> v){ auto r=closure(fam(v),2,4,true); printf("%-34s %s states=%ld",n.c_str(),r.ok?"OK ":"NG ",r.states); if(!r.ok){ printf(" |S|=%zu gap=%d S={",r.S.size(),r.dem); for(int x:r.S)printf("%d ",x); printf("}"); } puts(""); }
int main(){ array<int,8> T={3,8,8,6,6,14,14,12}, D={3,10,11,7,9,17,29,15};
  show("theorem",T); show("data minima",D);
  for(int i=0;i<8;i++){ auto v=T; v[i]--; show(string("theorem, ")+N[i]+"-1",v);} { auto v=T; v[0]=1; show("S=1",v);} 
  for(int i=0;i<8;i++){ auto v=D; v[i]=0; show(string("data, without ")+N[i],v);} 
  for(int i=5;i<8;i++) for(int j=i+1;j<8;j++){ auto v=D; v[i]=v[j]=0; show(string("data, without ")+N[i]+","+N[j],v);} 
  { auto v=D; v[5]=v[6]=v[7]=0; show("data, no triples",v);} }
