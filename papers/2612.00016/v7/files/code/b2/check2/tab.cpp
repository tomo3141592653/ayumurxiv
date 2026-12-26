#define main bmain
#include "../back/back.cpp"
#undef main
#include <vector>
#include <map>
// 表を総当たりの道と比べる。後ろ向きに時刻を足す: u から始め、長さ N まで、高さ LO-5..Y+1（≤mh）。各 (Z,L,G) の最小の下りの数。
int main(int c,char**v){ g=Y=atoi(v[1]); int N=atoi(v[2]); table(); long n=0,bad=0,eq=0; int B=LO-6;
  for(int u0=LO;u0<Y;u0++)for(int mh=LO;mh<=Y+1;mh++)for(int L=LO;L<=Y-2;L++)for(int zi=0;zi<6;zi++){ int all=(1<<nH)-1,Z=zi==0?all:zi==1?1<<(L-LO):zi==2?all&~(1<<(L-LO)):zi==3?all&0x55:zi==4?all&0xaa:all>>2; if(mh<u0)continue;
    // DP: f[u][G] 最小。G は −70..70
    const int W=75; std::vector<std::vector<int>> f(Y+2-B,std::vector<int>(2*W+1,99)),h; f[u0-B][W]=0; std::vector<int> best(2*W+1,99); if(u0==L)best[W]=0;
    for(int s=0;s<N;s++){ h.assign(Y+2-B,std::vector<int>(2*W+1,99)); for(int u=B;u<=Y+1;u++)for(int G=0;G<=2*W;G++)if(f[u-B][G]<99)for(int d=-1;d<=1;d+=2){ int w=u+d; if(w<B||w>mh||w>Y+1)continue; if(s==0&&u==Y-1&&d==1)continue; /* 状態の u=Y−1 は高い束の左端なので上へは延びない */ int G2=G+w-L; if(G2<0||G2>2*W)continue; int k=f[u-B][G]+((d==1&&w>=LO&&w<Y&&(Z>>(w-LO)&1))?1:0); if(k<h[w-B][G2])h[w-B][G2]=k; }
      f=h; for(int G=0;G<=2*W;G++)best[G]=min(best[G],f[L-B][G]); }
    for(int G=-W;G<=W;G++)if(best[G+W]<99){ int g=max(-C-1,min(C+1,G))+C+1; int t=DT[ix(Z,mh,L,u0)+g]; n++; if(t>best[G+W]){ if(bad++<5)printf("大きすぎる u=%d mh=%d L=%d Z=%x G=%d 表%d 実%d\n",u0,mh,L,Z,G,t,best[G+W]);} eq+=t==best[G+W]; } }
  printf("g=%d 欄 %ld 大きすぎ %ld 等しい %ld\n",g,n,bad,eq);
  for(int h=LO;h<=Y-2;h++){printf("h=%d 全Z:",h); for(int G=-3;G<=1;G++)printf(" G%d=%d",G,DT[ix((1<<nH)-1,h+1,h,h+1)+C+1+G]); puts("");} return 0;}
