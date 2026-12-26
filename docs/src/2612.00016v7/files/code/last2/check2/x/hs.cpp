// 階層式の下限つき後ろ向き探索（局所不等式の証明器）。設計は README.md、証明は ../proof.md。
//   ./hs REQ FORB K Q order memGB [abs]      費用 < K の続け方が残らなければ「残り ≥ K」＝証明。残れば最小の値と道筋を出す（K まで1ずつ上げる）
//   ./hs guide REQ FORB memGB < 語            本物の語をなぞる健全性の検査（guide.py の出力を読む）
#ifndef LOH
#define LOH -5 // 区間の下端（x からの差）。-6 で [x−6, x+…] になる。c/back/hs.cpp との違いはこの1か所だけ
#endif
#include <cstdio>
#include <cstddef>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <algorithm>
#include <ctime>
#include <sys/resource.h>
#include <unistd.h>
using namespace std;
const int NV=26, NEQ=12, NQ=14, NI=4, INF=1<<28, LO=LOH, OF=8, NH=16;
int Y,K,order_=1; bool Q[20],REQ[20],FORB[20];
bool onlyD=false; long long nodes=0,capn=0,innov=0,hits=0,stored=0,sk=0,nval=0,nsearch=0,cutabs[8],cutch=0;
struct E{int c; short v[NV]; };
struct R{E V;int L;bool B;};
struct St{ int nv; int lb[NV],ub[NV]; E eq[NEQ]; int ne;
  int u,maxh,nd,top; R q[NQ]; int nq; E P[NH]; bool pv[NH]; E in[NH][NI]; int ni[NH]; bool iok[NH];
  int c[NH],mm[NH],pr[NH],U[NH],Up[NH]; bool bu[NH]; int found; int djn,djv[3],djoj[3],djob[3]; /* x−6 の窓: 一番左の x−4 より左の大きい深い束の数と、3つまでの変数 */ int ns; int t; long val[NV]; bool nolem; int wa[NH]; /* q ∈ Q: いちばん左の q+2 への上りから今までの、q より下の面積の下限（WACAP で頭打ち） */ };
const int WACAP=20;
#include "common2.h"
static E K0(int c){E e;memset(&e,0,sizeof e);e.c=c;return e;}
static bool G=false; static int gu[9000],gn; static char gw[9000],gk[9000]; static int gdy,gd1,gr; static long gst=0; static bool gend; static const char*gwhy="";
static long ev(const St&S,const E&f){long s=f.c;for(int i=0;i<S.nv;i++)s+=f.v[i]*S.val[i];return s;}
#define GF(why) do{if(G)gwhy=why;return;}while(0)
static int SPL=getenv("SPL")?atoi(getenv("SPL")):1;
static bool t1ok(int h){return h<Y&&!FORB[h+OF];}
// q ∈ Q の窓の面積（補題 AR、proof.md）: d_q を読んだ後、窓が閉じるまで（B の請求が残る間）足す。余り A−4 が c′(q+1) に入る
static inline int wex(const St&S,int h){ int i=h-1+OF; return h>LO&&Q[i]&&(S.found>>i&1)?max(0,S.wa[i]-4):0; }
static inline void warea(St&S,int u,int n,int extra){ for(int q=LO;q<Y-2;q++){int i=q+OF; if(!Q[i]||q<=u)continue; if(S.found>>i&1){bool op=false; for(int k=0;k<S.nq;k++)op|=S.q[k].B&&S.q[k].L==q; if(!op)continue;} S.wa[i]=min(WACAP,S.wa[i]+n*(q-u)+extra);} }
static bool dposs(const St&S,int i){return !S.bu[i]&&(Q[i]||t1ok(i-OF));}
static int LB(const St&S,int h){int i=h+OF; if(!Q[i-1])return S.c[i]; bool df=S.found>>i&1; int nd=(!df&&(S.bu[i]||(!Q[i]&&!t1ok(h)&&h<Y-1)))?1:0;
  int ex=0; if(h==LO){int un=(S.mm[i]-3*S.U[i])-(S.pr[i]-3*S.Up[i]); ex=max(0,max(un-3,S.djn-1));} // x−6 の窓（補題 W、proof.md）
  return max(0,max(S.pr[i]+3*(S.U[i]-S.Up[i])+nd+ex+wex(S,h),S.c[i]-2)); }
static int cost(const St&S){int a=0; for(int h=LO;h<Y;h++)a+=LB(S,h); return a;}
static int needT; static bool hit=false; static int hitcost; // 探索が続け方を1つ見つけたらすぐ戻る
static int gct[40]; static int FL[20]; // chain.h 用（使わない）
#include "chain.h"
static char trs[20000],best[20000]; static int depthv=0; static bool tr=false;
static void put(St&S,const char*p){if(!tr||depthv)return; int l=strlen(p); memcpy(trs+S.ns,p,l+1);S.ns+=l;}
static void go(St&S);
static void pre(St&S,const E&a,const E&n){ for(int i=0;i<S.nq;i++){S.q[i].V=add(S.q[i].V,a);S.q[i].V=add(S.q[i].V,n,-S.q[i].L);} for(int h=LO+2;h<=Y+1;h++)if(S.pv[h+OF]){E&p=S.P[h+OF]; p=add(p,a);p=add(p,n,-(h-2));} }
static void arrive(St&S,int h){ S.u=h; for(int k=LO;k<h&&k<Y;k++)S.pr[k+OF]=S.mm[k+OF],S.Up[k+OF]=S.U[k+OF]; if(h>LO)S.djn=0; }
static void setup_(St&S,int h){ if(h>=LO+2){if(Q[h-2+OF]&&!(S.found>>(h-2+OF)&1))S.wa[h-2+OF]=0; S.P[h+OF]=K0(1);S.pv[h+OF]=true;} if(h<=Y){S.ni[h+OF]=0;S.iok[h+OF]=false;} }
static void one(St&S,int h){ warea(S,h,1,0); pre(S,K0(h),K0(1)); arrive(S,h); int i=h+2+OF;
  if(h+2<Y&&S.pv[i]&&!S.iok[i]){ const E&p=S.P[i]; long lo,hi; rng(S,p,lo,hi); if(lo<=0&&hi>=0){ if(lo==0&&hi==0)S.iok[i]=true; else if(S.ni[i]<NI)S.in[i][S.ni[i]++]=p; else {S.iok[i]=true;innov++;} } } }
static bool dead(St&S){ for(int i=0;i<S.nq;i++){ if(S.q[i].L>S.maxh)return true; long lo,hi; rng(S,S.q[i].V,lo,hi); if(S.maxh<=S.q[i].L&&hi<0)return true; if(S.q[i].B&&lo>0)return true; }
  int mis=needT&~S.found; if(mis>>(S.maxh+1+OF))return true; return false; }
static bool addeq(St&T,const E&V){ if(T.ne>=NEQ){capn++;return true;} T.eq[T.ne++]=V; return prop(T); }
static void check(St&S,int from){ if(hit)return;
  for(int i=from;i<S.nq;i++) if(S.q[i].L==S.u){ long lo,hi; rng(S,S.q[i].V,lo,hi); if(lo>0||hi<0)continue;
      if(lo==0&&hi==0){ S.q[i]=S.q[--S.nq]; i--; continue; }
      if(G){ if(ev(S,S.q[i].V)!=0)continue; E V=S.q[i].V; S.q[i]=S.q[--S.nq]; i--; if(!addeq(S,V))GF("式"); }
      else { St T=S; E V=T.q[i].V; T.q[i]=T.q[--T.nq]; if(addeq(T,V))check(T,i); if(hit)return; } }
  go(S); }
// P が分からない（簡単にした状態の）ときは請求を立てない
static void addreq(St&S,int h,bool B){ if(!S.pv[h+OF])return; if(S.nq>=NQ){capn++;return;} R&r=S.q[S.nq++]; r.L=h-2;r.B=B;r.V=S.P[h+OF]; }
template<class F> static void reqA(St&S,int h,F fin){ int i=h+OF; if(h-2<LO||S.iok[i]||!S.pv[i]){fin(S);return;}
  for(int k=0;k<S.ni[i];k++){ long lo,hi; rng(S,S.in[i][k],lo,hi); if(lo>0||hi<0)continue;
      if(G){ if(ev(S,S.in[i][k])!=0)continue; if(!addeq(S,S.in[i][k]))GF("式"); fin(S); return; }
      St T=S; if(addeq(T,S.in[i][k]))fin(T); if(hit)return; }
  addreq(S,h,false); fin(S); }
#define OKG(c) (!G||gg==c)
static void status(St&S,int h,int type2){ int i=h+OF; bool inQ=Q[i]; const char gg=G?gk[S.t]:0; if(G&&gg!='u'&&gg!='a'&&S.bu[i])GF("払いの種類");
  auto ck=[](St&T){check(T,0);}; bool dok=!S.bu[i]&&(type2?inQ:(!inQ&&t1ok(h)));
  if(OKG('d')&&dok){ St T=S; T.mm[i]+=1; T.bu[i]=1; T.found|=1<<i; put(T,"d"); if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2>=LO+2)addreq(T,h+2,true); reqA(T,h,ck);} } if(hit)return;
  if(OKG('a')){ St T=S; T.c[i]+=1;T.mm[i]+=1; put(T,"a"); if(cost(T)<K)reqA(T,h,ck); } if(hit)return;
  if(OKG('b')&&!inQ&&!REQ[i]&&!S.bu[i]){ St T=S; T.c[i]+=1;T.mm[i]+=1;T.bu[i]=1; put(T,"b"); if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2>=LO+2)addreq(T,h+2,true); check(T,0);} } if(hit)return;
  if(OKG('u')){ St T=S; T.c[i]+=4;T.mm[i]+=4;T.U[i]++; put(T,"u"); if(cost(T)<K)check(T,0); }
}
static int newvar(St&S,int lb,int ub,long val=0){ if(S.nv>=NV){fprintf(stderr,"変数が足りない\n");exit(2);} S.lb[S.nv]=lb;S.ub[S.nv]=ub; S.val[S.nv]=val; if(G&&(val<lb||val>ub))gwhy="変数の範囲"; return S.nv++; }
// 補題 W の検査（x−6 ∈ T_2 の窓、proof.md）: true なら、この状態を通る語に Σ c′ < K のものは無い。
// c′(LO) = (A−4) + m_out + 3D_0 + (1−D_2)。F より左の深い束は、窓の外（1単位）か、窓の中（面積 b がそのまま A に入る。d_{x−6} の谷の1本だけ 4 まで無料）。
// 余り r = (c′(LO) に許される値) − p − nd で取りうる束の大きさの組を全部試し、方程式と合うものが無ければ切る
static bool wtry(const St&S,int k,int r,int e,int out,bool val,int sing){ if(k==S.djn){ int n=S.djn; int nin=n-out; for(int o=0;o<=sing;o++)if(max(e,nin+sing-o-3)+out+o<=r){St T=S; return prop(T);} return false; }
  int z=S.djv[k],oj=S.djoj[k],ob=S.djob[k]; if(out+e>r)return false; if(wtry(S,k+1,r,e,out+1,val,sing))return true;
  for(int va=0;va<2;va++){ if(va&&val)continue; for(int b=va?4:1;e+out+b-(va?4:0)<=r;b++)for(int j=va?2:1;j<=b;j++){ if(j*j<b||(b-j)%2)continue; int vj=j-oj,vb=(b-j)/2-ob; if(S.lb[z]>vj||S.ub[z]<vj||S.lb[z+1]>vb||S.ub[z+1]<vb)continue; St T=S; T.lb[z]=T.ub[z]=vj;T.lb[z+1]=T.ub[z+1]=vb; St P=T; if(!prop(P))continue; if(wtry(T,k+1,r,e+b-(va?4:0),out,val||va,sing))return true; } }
  return false; }
static bool lemS(const St&S){ int i=LO+OF; if(!Q[i-1])return false; int un=(S.mm[i]-3*S.U[i])-(S.pr[i]-3*S.Up[i]); if(un<=0)return false;
  int l=0; for(int h=LO+1;h<Y;h++)l+=LB(S,h); int nd=(!(S.found>>i&1)&&(S.bu[i]||(!Q[i]&&!t1ok(LO))))?1:0; /* LB と同じ */ int r=K-1-l-(S.pr[i]+3*(S.U[i]-S.Up[i]))-nd; if(r<0)return true; if(r>4||S.djn>3)return S.djn-1>r; return !wtry(S,0,r,0,0,false,un-S.djn); }
// 補題 P（proof.md）: 開いている請求の高さ L と、まだ読んでいない必要な D_2 の下りの高さは、語が t より前に必ず通る。
// それより低い高さの下りは、読んだ分が全部もう h+1 以上の時刻より後にあるので、arrive と同じ扱いにしてよい
static void settle(St&S){ int top=-99; for(int i=0;i<S.nq;i++)top=max(top,S.q[i].L); int un=needT&~S.found; if(un)top=max(top,31-__builtin_clz(un)-OF);
  for(int k=LO;k<top&&k<Y;k++)S.pr[k+OF]=S.mm[k+OF],S.Up[k+OF]=S.U[k+OF]; if(top>LO)S.djn=0; }
#include "canon2.h"
enum{PLAIN0,PLAIN,TOPN,TOPL,MARK};
static void high(St&S,int type2){ const bool od0=onlyD; onlyD=false; const int h=Y-1,i=h+OF; bool inQ=Q[i]; char b[40]; const bool needTop=REQ[i]||Q[i];
  char gg=0; int q=0,na=-1,nb=0,gp=0,gq=0,gv=0; 
  if(G){ gg=gk[S.t-1]; q=S.t-1; bool hasm=false,hasr=false; while(q>=0&&gu[q]>=Y-1){na+=gu[q]==Y-1;nb+=gu[q]==Y+1; if(q==gdy)hasm=order_==2; if(q==gr)hasr=needTop; q--;}
    if(q<0&&gu[0]>Y-1){ gend=S.nq==0&&(S.found&needT)==needT; if(!gend)gwhy="語の始まり"; return; }
    if(hasr){ for(int k=q+1;k<=gr;k++)gq+=gu[k]==Y-1; gq--; gp=na-gq; } if(hasm){ for(int k=q+1;k<gdy;k++)gq+=gu[k]==Y-1; gq--; gp=na-gq-1; }
    gv= hasm?MARK: na==0?PLAIN0: nb==0?PLAIN: hasr?TOPL:TOPN; }
  static const int ord[4]={3,1,2,0};
  for(int v=0;v<5;v++){ if(G&&v!=gv)continue;
    if(v!=PLAIN0&&S.maxh<Y)continue; if((v==TOPN||v==TOPL)&&S.maxh<Y+1)continue; if(v==TOPL&&!needTop)continue; if(v==MARK&&!(needT&~S.found&(1<<(Y+OF))))continue;
    for(int kk=0;kk<4;kk++){ int k=ord[kk]; if(hit)return; if(od0&&k!=3)continue; if(!OKG("uabd"[k]))continue;
      if(k>=2&&(S.bu[i]||v==TOPN||v==TOPL||(needTop&&S.top==1)))continue; if(k==2&&(inQ||REQ[i]))continue; if(k==3&&(type2?!inQ:(inQ||!t1ok(h))))continue;
      St T=S; pre(T,K0(h),K0(1)); arrive(T,h); T.nd=-1; T.t=q+1;
      if(k>=2){T.bu[i]=1;T.maxh=min(T.maxh,Y);} if(k==3)T.found|=1<<i;
      T.c[i]+=k==0?4:k==3?0:1; T.mm[i]+=k==0?4:1; T.U[i]+=k==0; if(cost(T)>=K)continue;
      if(tr&&!depthv){sprintf(b," %s%d%c",v==PLAIN0?"":v==PLAIN?"^":v==TOPN?"^t":v==TOPL?"^T":"^m",h,"uabd"[k]);put(T,b);}
      bool haveV=k>=2&&S.top==2&&T.pv[Y+1+OF];
      auto rest=[&](St&W0){ St W=W0; E a=K0(0),n=K0(0); const E V0=W.P[Y+1+OF];
        if(v==PLAIN0){ if(haveV&&!addeq(W,V0))GF("窓 y−1"); check(W,0); return; }
        if(v==PLAIN||v==TOPN){ int A1=newvar(W,1,INF,na); a.v[A1]=2*Y-1;n.v[A1]=2; if(v==TOPN){int B1=newvar(W,1,INF,nb); a.v[B1]=2*Y+1;n.v[B1]=2; W.top=1;}
          if(haveV){ long vv=G?-ev(W,V0):0; int k1=newvar(W,0,INF,vv),m1=newvar(W,0,INF,G?na-vv:0); E e=V0; e.v[k1]+=1; if(!addeq(W,e))GF("窓 y−1"); E f=K0(0); f.v[A1]=1;f.v[k1]=-1;f.v[m1]=-1; if(!addeq(W,f))GF("窓 y−1"); }
          pre(W,a,n); }
        else if(v==TOPL){ int p1=newvar(W,1,INF,gp),b1=newvar(W,1,INF,nb),q1=newvar(W,0,INF,gq);
          a.c=-Y-(Y-1); n.c=-2; a.v[p1]=2*Y-1;n.v[p1]=2; a.v[b1]=2*Y+1;n.v[b1]=2; pre(W,a,n);
          pre(W,K0(Y),K0(1)); W.P[Y+1+OF]=K0(1);W.pv[Y+1+OF]=true; W.top=2;W.maxh=min(W.maxh,Y);
          a=K0(Y-1);n=K0(1);a.v[q1]=2*Y-1;n.v[q1]=2; pre(W,a,n); }
        else { int p1=newvar(W,0,INF,gp),q1=newvar(W,0,INF,gq);
          a.v[p1]=2*Y-1;n.v[p1]=2; pre(W,a,n); W.P[Y+OF]=K0(1);W.pv[Y+OF]=true; addreq(W,Y,false); W.found|=1<<(Y+OF);
          a=K0(2*Y-1);n=K0(2);a.v[q1]=2*Y-1;n.v[q1]=2; pre(W,a,n); }
        W.pr[i]=W.mm[i];W.Up[i]=W.U[i]; W.P[Y+OF]=K0(1);W.pv[Y+OF]=true; if(cost(W)<K)go(W); };
      if(k==1||k==3)reqA(T,h,rest); else rest(T); } } }
static void expand(St&S){ int u=S.u; char b[24]; bool okUp=true,okDn=true; bool pt=tr&&!depthv;
  for(int i=0;i<S.nq;i++)if(S.q[i].B){int h=S.q[i].L; if(u==h)okUp=false; else if(u==h+1)okDn=false; }
  if(u==Y-1)okDn=false;
  if(G){ if(gw[S.t-1]=='+'?!okUp:!okDn)GF("B の窓の形"); if(gw[S.t-1]=='+')okDn=false; else {okUp=false; if(u+1>S.maxh)GF("高さの上限");} }
  if(okDn&&u+1<=S.maxh){ int h=u+1,t2=S.nd<0; if(h<Y-1){ St T=S; T.t--; one(T,h); T.nd=-1; if(pt){sprintf(b," %d",h);put(T,b);} status(T,h,t2);} else high(S,t2); } if(hit)return;
  if(okUp){ if(u-1>=LO){ St T=S; T.t--; one(T,u-1); setup_(T,u); T.nd=1; if(pt){sprintf(b," %d",u-1);put(T,b);} check(T,0);}
    else for(int z=0;z<2+SPL;z++){ /* z=0: j=0、1: j>SPL、2: j=1（b=1）、3: j=2（b≤4）。b ≤ j² */ if(hit)return; St T=S; E a=K0(LO-1),n=K0(1); long J=0,ar=0;
        if(G){ int q=S.t-1; while(q>=0&&gu[q]<LO){ar+=LO-1-gu[q];q--;} if(q<0){ gend=S.nq==0&&(S.found&needT)==needT; if(!gend)gwhy="語の始まり"; return; } J=(S.t-1-q-1)/2; if(z!=(J==0?0:J>SPL?1:J+1))continue; T.t=q; }
        if(z){int j=newvar(T,z==1?SPL+1:z-1,z==1?INF:z-1,J),B=newvar(T,0,z==1?INF:z-2,(ar-J)/2); (void)B; /* 面積 b = j + 2B（b ≡ j mod 2） */ n.v[j]=2; a.v[j]=2*(LO-1)-1; a.v[j+1]=-2; if(T.djn<3){T.djv[T.djn]=j;T.djoj[T.djn]=T.djob[T.djn]=0;} T.djn++; }
        {int J0=z==0?0:z==1?SPL+1:z-1; warea(T,LO-1,2*J0+1,J0);} pre(T,a,n); one(T,LO); if(pt){sprintf(b,z==0?" . %d":z==1?" [~] %d":z==2?" [1] %d":" [2] %d",LO);put(T,b);} T.nd=-1; status(T,LO,z>0);} } }
#include "hier.h"
static void run(){ needT=0; for(int h=LO;h<Y;h++)if(Q[h+OF]||REQ[h+OF])needT|=1<<(h+OF); if(order_==2)needT|=1<<(Y+OF);
  static St S; memset(&S,0,sizeof S); S.maxh=Y+1; const bool needTop=REQ[Y-1+OF]||Q[Y-1+OF];
  if(order_==2){ S.maxh=Y; S.t=gd1+1; S.u=Y-2; arrive(S,Y-2); setup_(S,Y-1); S.nd=1; put(S,"y'"); onlyD=true; high(S,0); return; }
  // 起点の束（d_y の直前まで）。0: Y+1 を読まない（needTop なら、もっと左で必ず読む）、1: 読むが一番左ではない、2: 一番左の Y+1 を含む、
  // 3: f_{y+1} > d_y で、d_y と f_{y+1} の間に y−1 からの下りが無い（d_y+1 から f_{y+1}−2 までの y の時刻の数 f ≥ 0）、4: 同じで下りがある（費用 +1）
  for(int v=0;v<5;v++){ if(hit)return; St T=S; if(v>=2&&!needTop)continue; int q=0,na=-1,nb=0,gq=0,gf=0;
    if(G){ q=gdy-1; bool hasr=false; while(q>=0&&gu[q]>=Y-1){na+=gu[q]==Y-1;nb+=gu[q]==Y+1; if(q==gr)hasr=needTop; q--;} if(hasr){for(int k=q+1;k<=gr;k++)gq+=gu[k]==Y-1; gq--;}
      bool dn=false; if(gr>gdy)for(int k=gdy+1;k<gr;k++){dn|=gu[k]==Y-1&&gw[k]=='-';gf+=gu[k]==Y;} if(v!=(needTop&&gr>gdy?(dn?4:3):nb==0?0:hasr?2:1))continue; } T.t=q+1;
    if(v>=3)T.maxh=Y; if(v==3){ int f=newvar(T,0,INF,gf); T.P[Y+1+OF]=K0(1);T.P[Y+1+OF].v[f]=1;T.pv[Y+1+OF]=true;T.top=2; } if(v==4){T.c[Y-1+OF]+=1; if(cost(T)>=K)continue;} if(v==0&&needTop)T.top=1;
    T.u=Y-1; R r; r.V=K0(1); r.L=Y-2;r.B=false; T.q[T.nq++]=r; pre(T,K0(Y),K0(1)); E a=K0(Y-1),n=K0(1);
    if(v!=2){ int a1=newvar(T,0,INF,na); a.v[a1]=2*Y-1;n.v[a1]=2; if(v==1){int b1=newvar(T,1,INF,nb); a.v[b1]=2*Y+1;n.v[b1]=2;T.top=1;} pre(T,a,n); }
    else { int p1=newvar(T,0,INF,na-gq),b1=newvar(T,1,INF,nb),q1=newvar(T,0,INF,gq);
      a=K0(-Y);n=K0(-1);a.v[p1]=2*Y-1;n.v[p1]=2;a.v[b1]=2*Y+1;n.v[b1]=2; pre(T,a,n); pre(T,K0(Y),K0(1)); T.P[Y+1+OF]=K0(1);T.pv[Y+1+OF]=true;T.top=2;T.maxh=Y;
      a=K0(Y-1);n=K0(1);a.v[q1]=2*Y-1;n.v[q1]=2; pre(T,a,n); }
    static const char*nm[5]={"y","yt","yT","yf","yg"}; T.nd=1; T.P[Y+OF]=K0(1);T.pv[Y+OF]=true; put(T,nm[v]); go(T); } }
static void parse(const char*s,bool*A){ if(!strcmp(s,"-"))return; char b[99];strcpy(b,s);for(char*p=strtok(b,",");p;p=strtok(0,","))A[atoi(p)+OF]=1; }
static void setY(){ for(int h=8;h>=0;h--)if(REQ[h+OF]){Y=h;break;} REQ[Y+OF]=0; }
int main(int ac,char**av){ rlimit rl{RLIM_INFINITY,RLIM_INFINITY}; if(!getenv("HS_STACK")){ setrlimit(RLIMIT_STACK,&rl); setenv("HS_STACK","1",1); execvp(av[0],av); }
  clock_t t0=clock(); if(getenv("BCAP"))bcap=atoi(getenv("BCAP"));
  if(!strcmp(av[1],"guide")){ parse(av[2],REQ);parse(av[3],FORB);setY();meminit(atof(av[4])); if(ac>5)absm=strtol(av[5],0,0);
    static char w[9000],k[9000]; int x; long n=0,bad=0,n2=0; table(); int oldq=-1;
    while(scanf("%d %8999s %8999s",&x,w,k)==3){ gn=strlen(w); gu[0]=-x; for(int i=0;i<gn;i++){gw[i]=w[i];gk[i]=k[i];gu[i+1]=gu[i]+(w[i]=='+'?1:-1);}
      memset(Q,0,sizeof Q); gdy=gd1=gr=-1; for(int i=0;i<gn;i++){ if(gu[i+1]==Y+1&&gr<0)gr=i; if(k[i]=='d'&&w[i+1]=='+'){if(gu[i]==Y)gdy=i;if(gu[i]==Y-1)gd1=i;} }
      if(gdy<0){printf("d_y が無い\n");return 1;} order_=(REQ[Y-1+OF]&&gd1>gdy)?2:1; int c[40]={0},tot=0; if(order_==2)n2++;
      for(int i=0;i<gn;i++)if(w[i]=='-'){int h=gu[i]; if(k[i]=='d'&&w[i+1]=='-'&&h>=LO-1&&h<Y&&(h<Y-1||i<gdy))Q[h+OF]=1; if(h>=LO&&h<Y)c[h+OF]+=k[i]=='u'?4:k[i]=='d'?0:1;}
      int qk=order_; for(int h=LO;h<Y;h++)tot+=c[h+OF]-2*Q[h-1+OF]; for(int j=0;j<20;j++)qk=qk*2+Q[j]; if(qk!=oldq){memclear();oldq=qk;}
      for(int h=LO;h<Y;h++)gct[h+OF]=c[h+OF]-2*Q[h-1+OF]; G=true;gend=false;gwhy="";hit=false;depthv=0;K=tot+1;run();G=false;n++; if(!gend||*gwhy){bad++;if(bad<8)printf("切られた(%s) x=%d 順%d 和=%d %s\n",gwhy,x,order_,tot,w);} }
    printf("なぞった組 %ld（順2 %ld） 切られた %ld 状態 %ld %.0f秒\n",n,n2,bad,gst,(double)(clock()-t0)/CLOCKS_PER_SEC); return bad>0; }
  parse(av[1],REQ);parse(av[2],FORB);setY(); int K1=atoi(av[3]); parse(av[4],Q); order_=atoi(av[5]); meminit(atof(av[6])); if(ac>7)absm=strtol(av[7],0,0); table(); tr=true; int from=ac>8?atoi(av[8]):1;
  for(K=from;K<=K1;K++){ hit=false; run(); if(hit)break; if(ac>9)printf("  K=%d まで無し 節点 %lld 記憶 %lld %.0f秒\n",K,nodes,stored,(double)(clock()-t0)/CLOCKS_PER_SEC),fflush(stdout); }
  if(hit)printf("続け方あり 値=%d %s\n",hitcost,best);
  if(AUD)printf("鍵の検査: 残り費用 %lld 回、省いた鍵が同じで元の鍵が違う %lld、食い違い %lld\n",audn,audm,audbad);
  printf("REQ=%s FORB=%s Q=%s 順%d 下限 %d%s 節点 %lld 記憶 %lld 的中 %lld 補題S %lld 請求の束 %lld 簡単な状態 %lld/%lld/%lld/%lld/%lld 式あふれ %lld 候補あふれ %lld 表あふれ %lld 桁あふれ %lld %.0f秒\n",av[1],av[2],av[4],order_,hit?hitcost:K1,hit?"（到達）":" 以上",nodes,stored,hits,sk,cutch,cutabs[0],cutabs[1],cutabs[2],cutabs[3],cutabs[4],capn,innov,memfull,lpof,(double)(clock()-t0)/CLOCKS_PER_SEC); return hit; }
