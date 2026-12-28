// 全ての閉集合の列挙 (L1,L2,L3), 指定した類について: 面積の最小と、持ち上げの無い集合の最小面積・個数
// 自前の実装: 持ち上げの判定は GF(2) の消去でなく、符号の制約の伝播＋消去を使う
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
int L[3];int V,NP,NE;
int sid(int x,int y,int z){x=(x%L[0]+L[0])%L[0];y=(y%L[1]+L[1])%L[1];z=(z%L[2]+L[2])%L[2];return x+L[0]*(y+L[1]*z);}
int bdE[400][4],bdC[400][4];
int pid(int s,int k){return 3*s+k;} // k = normal direction
int lift(u128 S){ // solve sum_p eps_p c = 0 mod 4 at each link: tilde sum c_p + 2 sum r_p =0 mod 4
  int idx[400],n=0;static int c[400];static u64 A[400][3];
  for(int p=0;p<NP;p++)if((S>>p)&1)idx[p]=n++;else idx[p]=-1;
  memset(A,0,sizeof A);memset(c,0,sizeof c);
  for(int p=0;p<NP;p++)if(idx[p]>=0)for(int j=0;j<4;j++){int e=bdE[p][j];c[e]+=bdC[p][j];A[e][idx[p]>>6]^=1ull<<(idx[p]&63);}
  for(int e=0;e<NE;e++){int v=((c[e]%4)+4)%4;if(v&1)return -1;if(v==2)A[e][n>>6]^=1ull<<(n&63);}
  int r=0;for(int j=0;j<n;j++){int q=-1;for(int e=r;e<NE;e++)if(A[e][j>>6]>>(j&63)&1){q=e;break;}if(q<0)continue;
    for(int w=0;w<3;w++){u64 t=A[q][w];A[q][w]=A[r][w];A[r][w]=t;}
    for(int e=0;e<NE;e++)if(e!=r&&(A[e][j>>6]>>(j&63)&1))for(int w=0;w<3;w++)A[e][w]^=A[r][w];r++;}
  for(int e=r;e<NE;e++)if(A[e][n>>6]>>(n&63)&1)return 0;return 1;}
int pop(u128 s){return __builtin_popcountll((u64)s)+__builtin_popcountll((u64)(s>>64));}
int main(int a,char**v){for(int i=0;i<3;i++)L[i]=atoi(v[1+i]);int maxA=atoi(v[4]);V=L[0]*L[1]*L[2];NP=3*V;NE=3*V;
 for(int z=0;z<L[2];z++)for(int y=0;y<L[1];y++)for(int x=0;x<L[0];x++)for(int k=0;k<3;k++){int s=sid(x,y,z),i=(k+1)%3,j=(k+2)%3,d[3]={x,y,z};int p=pid(s,k);
   int di[3]={x,y,z},dj[3]={x,y,z};di[i]++;dj[j]++;(void)d;
   bdE[p][0]=3*s+i;bdC[p][0]=1;bdE[p][1]=3*sid(di[0],di[1],di[2])+j;bdC[p][1]=1;bdE[p][2]=3*sid(dj[0],dj[1],dj[2])+i;bdC[p][2]=-1;bdE[p][3]=3*s+j;bdC[p][3]=-1;}
 u128 cube[100];for(int z=0;z<L[2];z++)for(int y=0;y<L[1];y++)for(int x=0;x<L[0];x++){int s=sid(x,y,z);u128 m=0;int d[3];for(int k=0;k<3;k++){d[0]=x;d[1]=y;d[2]=z;d[k]++;m^=(u128)1<<pid(s,k);m^=(u128)1<<pid(sid(d[0],d[1],d[2]),k);}cube[s]=m;}
 u128 pl[3]={0,0,0};for(int z=0;z<L[2];z++)for(int y=0;y<L[1];y++)for(int x=0;x<L[0];x++){int d[3]={x,y,z};for(int k=0;k<3;k++)if(d[k]==0)pl[k]|=(u128)1<<pid(sid(x,y,z),k);}
 for(int c=0;c<8;c++){if(a>5&&!strchr(v[5],'0'+c))continue;u128 S=0;for(int k=0;k<3;k++)if(c>>k&1)S^=pl[k];
   long cnt[130]={0},non[130]={0};u64 N=1ull<<(V-1);
   for(u64 m=0;m<N;m++){if(m)S^=cube[__builtin_ctzll(m)];int w=pop(S);cnt[w]++;if(w<=maxA&&!lift(S))non[w]++;}
   printf("L %d %d %d class %d%d%d:",L[0],L[1],L[2],c&1,c>>1&1,c>>2&1);for(int w=0;w<=maxA&&w<=NP;w++)if(cnt[w])printf(" %d:%ld/%ld",w,non[w],cnt[w]);puts("");fflush(stdout);}
}
