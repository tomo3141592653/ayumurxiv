// 点検用: g=1 の表 DT が、実際に左へ延ばした道の下りの数を超えないか（長さ N 以下を全部）
#define main main_unused
#include "../back/back1.cpp"
#undef main
long n=0,badn=0,eq=0; static bool hit[8][8][8][150]; int cn[8],U0,MH; long G0[8]; 
void rec(int u,int len,int N,int S,int cnt){ // S=Σu, cnt=個数。L ごとに G=S−L*cnt
  if(u>=LO&&u<=-1&&cnt>=0){int L=u; int G=S-L*cnt; int gi=G< -C?0:G>C?2*C+2:G+C+1; if(cnt>0||1)for(int Z=0;Z<64;Z++){int c=0; for(int k=0;k<6;k++)if(Z>>k&1)c+=cn[k]; int d=DT[ix(Z,MH,L,U0)+gi]; n++; if(d>c){if(badn++<5)printf("NG Z=%d mh=%d L=%d u=%d G=%d 表%d 実%d\n",Z,MH,L,U0,G,d,c);} eq+=d==c;}}
  if(len==N)return; for(int d=-1;d<=1;d+=2){int v=u+d; if(cnt==0&&U0==Y-1&&d>0)continue; if(v>MH)continue; bool dn=d>0&&v>=LO&&v<Y; if(dn)cn[v-LO]++; rec(v,len+1,N,S+v,cnt+1); if(dn)cn[v-LO]--; } }
int main(int c,char**v){ g=Y=1; table(); int N=atoi(v[1]); for(MH=LO;MH<=Y+1;MH++)for(U0=LO;U0<Y;U0++){ if(U0>MH&&0)continue; memset(cn,0,sizeof cn); rec(U0,0,N,0,0);} printf("比べた数 %ld 表が大きすぎ %ld 等号 %ld\n",n,badn,eq); }
