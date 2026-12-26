// (B_1°) の後ろ読み探索器。b1_proof.md / b2_proof.md §4 / paper.md の文章だけから書いた独立版。
// 高さはすべて x を 0 とする相対値。LO = -5。時刻は右 (t*) から左へ読む。
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <algorithm>
#include <queue>
#include <random>
#include <map>
#include <ctime>
using namespace std;
typedef long long ll;
static const int LO=-5, MV=64, INF=1000000000, GM=60, ME=40, MR=24;
#define IX(h) ((h)+5)           // 高さ -5..2 -> 0..7
struct F{ int k; int8_t c[MV]; };
static inline void fz(F&a){memset(&a,0,sizeof a);}
struct Req{ int8_t L; int8_t isB; F N,U; };
struct S{
  int8_t u,nxt,H,nreq,neq,nv;
  uint8_t need;                 // まだ読んでいない必要な D2-down（高さ -5..-1 のビット）
  bool dx,dy,seen1,seen2,frozen,dyx;  // dyx: d_y の直前が x
  F N,U;                        // #[t,t*], Σ_[t,t*] u
  F aN[8],aU[8]; int ai[8];     // 高さ h への一番左の到着 (up の時刻 r) の N,U と path 添字
  int c[6],m[6],m0[6],p[6]; uint8_t Bu,bo;   // Bu: B を使った, bo: B だけの下り
  int mm,P;
  Req rq[MR]; F eq[ME];
  int lb[MV],ub[MV]; int8_t par[MV];         // par[v]>=0: v は深いブロックの B で par は j
  int tt;
};
// 設定
static int K,Q; static char ORD; static bool useS; static int sQ=-1;
static bool stopFirst; static ll nodes,surv,nodeLimit=-1; static bool found,aborted;
static bool verbose=false,noWin=false;
static bool weak=false; // 環境変数 WEAK=1: 本文より強くした切り方（余り 0、窓が h-2 を通る、A の証人が確定した b の除外）を使わない
static inline bool inQ(int h){return h>=-6&&h<=-1&&((Q>>(h+6))&1);}
struct PE{int8_t h; F N,U;}; static PE path_[4096]; static int plen;
struct LogE{int8_t kind,h; char ch; int v1,v2;}; static LogE lg[4096]; static int nlg;
// なぞる検査
static bool TR=false; static const int*W; static const char*CH; static int trDx,trDy; static ll val[MV];
static bool trReached; static int trSteps; static string trErr;
static ll ev(const F&f,int nv){ll r=f.k;for(int i=0;i<nv;i++)r+=(ll)f.c[i]*val[i];return r;}

// ---------- 方程式 ----------
static inline void rng(const S&s,const F&f,int&lo,int&hi){
  ll a=f.k,b=f.k;
  for(int i=0;i<s.nv;i++){int c=f.c[i]; if(!c)continue;
    if(c>0){a+=(ll)c*s.lb[i]; b=(s.ub[i]>=INF||b>=INF)?(ll)4*INF:b+(ll)c*s.ub[i];}
    else {b=b>=(ll)2*INF?b:b+(ll)c*s.lb[i]; a=(s.ub[i]>=INF||a<=-(ll)INF)?-(ll)4*INF:a+(ll)c*s.ub[i];}
  }
  // 途中で無限大に触れたら無限大のまま
  bool ia=false,ib=false; for(int i=0;i<s.nv;i++) if(f.c[i]&&s.ub[i]>=INF){ if(f.c[i]>0)ib=true; else ia=true;}
  lo=ia?-INF:(int)max<ll>(a,-INF); hi=ib?INF:(int)min<ll>(b,INF);
}
static bool propagate(S&s){
  for(int it=0;it<60;it++){
    bool ch=false;
    for(int e=0;e<s.neq;e++){
      const F&f=s.eq[e]; ll mn=f.k,mx=f.k; int inmn=0,inmx=0; int g=0; ll rk=f.k;
      for(int i=0;i<s.nv;i++){int c=f.c[i]; if(!c)continue;
        if(s.lb[i]==s.ub[i]) rk+=(ll)c*s.lb[i]; else g=__gcd(g,abs(c));
        if(c>0){mn+=(ll)c*s.lb[i]; if(s.ub[i]>=INF)inmx++; else mx+=(ll)c*s.ub[i];}
        else {mx+=(ll)c*s.lb[i]; if(s.ub[i]>=INF)inmn++; else mn+=(ll)c*s.ub[i];}}
      if(g==0){ if(rk!=0) return false; continue; }
      if(rk%g) return false;
      if((!inmn&&mn>0)||(!inmx&&mx<0)) return false;
      for(int i=0;i<s.nv;i++){int c=f.c[i]; if(!c||s.lb[i]==s.ub[i])continue;
        // c x = -(rest); rest in [mn-ci, mx-ci]
        bool ubi=s.ub[i]>=INF;
        // rest の下限・上限
        bool rmnInf,rmxInf; ll rmn=0,rmx=0;
        if(c>0){ rmnInf=inmn>0; rmn=mn-(ll)c*s.lb[i]; rmxInf=(inmx-(ubi?1:0))>0; rmx=ubi?mx:mx-(ll)c*s.ub[i]; }
        else { rmnInf=(inmn-(ubi?1:0))>0; rmn=ubi?mn:mn-(ll)c*s.ub[i]; rmxInf=inmx>0; rmx=mx-(ll)c*s.lb[i]; }
        // c x in [-rmx,-rmn]
        ll nl=s.lb[i],nu=s.ub[i];
        auto fl=[](ll a,ll b){ll q=a/b; if((a%b)&&((a<0)!=(b<0)))q--; return q;};
        auto ce=[&](ll a,ll b){return -fl(-a,b);};
        if(c>0){ if(!rmnInf)nu=min(nu,fl(-rmn,c)); if(!rmxInf)nl=max(nl,ce(-rmx,c)); }
        else { if(!rmnInf)nl=max(nl,ce(-rmn,c)); if(!rmxInf)nu=min(nu,fl(-rmx,c)); }
        if(nl>nu) return false;
        if(nl>INF/4) return true;   // 発散。判定は LP にまかせる
        if(nl!=s.lb[i]||nu!=s.ub[i]){ s.lb[i]=(int)nl; s.ub[i]=(int)min<ll>(nu,INF); ch=true;
          mn=mx=f.k; inmn=inmx=0;
          for(int q=0;q<s.nv;q++){int d=f.c[q]; if(!d)continue;
            if(d>0){mn+=(ll)d*s.lb[q]; if(s.ub[q]>=INF)inmx++; else mx+=(ll)d*s.ub[q];}
            else {mx+=(ll)d*s.lb[q]; if(s.ub[q]>=INF)inmn++; else mn+=(ll)d*s.ub[q];}}
        }
      }
    }
    for(int i=0;i<s.nv;i++) if(s.par[i]>=0){ int j=s.par[i];   // 0<=B<=j(j-1)/2
      if(s.ub[j]<20000){int mxb=s.ub[j]*(s.ub[j]-1)/2; if(mxb<s.ub[i]){s.ub[i]=mxb;ch=true;}}
      while((ll)s.lb[j]*(s.lb[j]-1)/2<s.lb[i]){s.lb[j]++;ch=true;}
      if(s.lb[i]>s.ub[i]||s.lb[j]>s.ub[j]) return false; }
    if(!ch) break;
  }
  return true;
}
// 整数だけの第1段階単体法。あふれたら「解あり」とみなす。
static bool lpFeasible(const S&s){
  static __int128 T[ME+MV][MV*2+2]; 
  int col[MV],n=0; for(int i=0;i<s.nv;i++) col[i]=-1;
  for(int e=0;e<s.neq;e++)for(int i=0;i<s.nv;i++)if(s.eq[e].c[i]&&col[i]<0&&s.lb[i]!=s.ub[i])col[i]=n++;
  int m=0; int nb=0; vector<int> bv;
  for(int i=0;i<s.nv;i++)if(col[i]>=0&&s.par[i]>=0&&s.ub[i]<INF)bv.push_back(i);
  int tot=n+(int)bv.size(); if(tot>2*MV)return true;
  for(int e=0;e<s.neq;e++){ ll k=s.eq[e].k; bool any=false; for(int j=0;j<=tot;j++)T[m][j]=0;
    for(int i=0;i<s.nv;i++){int c=s.eq[e].c[i]; if(!c)continue; k+=(ll)c*s.lb[i]; if(col[i]>=0){T[m][col[i]]=c;any=true;}}
    if(!any){if(k!=0)return false; continue;}
    T[m][tot]=-k; if(k>0)for(int j=0;j<=tot;j++)T[m][j]=-T[m][j]; m++; }
  for(int i:bv){for(int j=0;j<=tot;j++)T[m][j]=0; T[m][col[i]]=1;T[m][n+nb]=1;nb++;T[m][tot]=s.ub[i]-s.lb[i];m++;}
  for(int j=0;j<=tot;j++){T[m][j]=0;for(int r=0;r<m;r++)T[m][j]+=T[r][j];}
  vector<int> bas(m); for(int r=0;r<m;r++)bas[r]=100000+r;
  __int128 D=1; const __int128 LIM=(__int128)1<<62;
  for(int it=0;it<400;it++){
    int e=-1; for(int j=0;j<tot;j++)if(T[m][j]>0){bool isb=false;for(int r=0;r<m;r++)if(bas[r]==j)isb=true; if(!isb){e=j;break;}}
    if(e<0) return T[m][tot]==0;
    int l=-1; for(int r=0;r<m;r++)if(T[r][e]>0){ if(l<0){l=r;continue;}
      __int128 a=T[r][tot]*T[l][e],b=T[l][tot]*T[r][e]; if(a<b||(a==b&&bas[r]<bas[l]))l=r;}
    if(l<0) return true;        // 起きないはず
    __int128 pv=T[l][e];
    for(int r=0;r<=m;r++)if(r!=l){__int128 q=T[r][e]; for(int j=0;j<=tot;j++){__int128 v=(T[r][j]*pv-q*T[l][j])/D; if(v>LIM||v<-LIM)return true; T[r][j]=v;}}
    // 目的行の人工変数の扱い: 基底の人工変数だけの和にする必要はない（z 行は Σ人工 の表示のまま更新される）
    D=pv; bas[l]=e;
    // 行 l はそのまま（分母 D=pv で見て単位）
  }
  return true;
}
static bool addEq(S&s,const F&f){
  if(TR){ if(ev(f,s.nv)!=0){trErr="eq not satisfied by word";} }
  if(s.neq>=ME){fprintf(stderr,"too many eq\n");exit(9);}
  s.eq[(int)s.neq++]=f; if(!propagate(s))return false; if(s.neq>=2)return lpFeasible(s); return true;
}
static int newVar(S&s,int lb,int ub,ll v,int par=-1){
  if(s.nv>=MV){fprintf(stderr,"too many vars\n");exit(9);}
  int i=s.nv++; s.lb[i]=lb;s.ub[i]=ub;s.par[i]=par; val[i]=v;
  if(TR&&(v<lb||v>ub)) trErr="var out of box"; return i;
}
// ---------- これから要る下りの表 ----------
static uint8_t TB[6][5][6][64][2*GM+1]; // [H -4..1][L -5..-1][u -5..0][Z][G]
static uint8_t WT[5][64];               // 未読の Type II の窓（和 -1、h-2 を通る）
static void buildTables(){
  for(int H=-4;H<=1;H++)for(int L=-5;L<=-1;L++)for(int Z=0;Z<64;Z++)for(int u=-5;u<=0;u++){
    uint8_t*O=TB[H+4][L+5][u+5][Z]; memset(O,255,2*GM+1);
    static int d[6][2*GM+1]; for(auto&r:d)for(int&x:r)x=255;
    if(u>H)continue;
    deque<pair<int,int>> q; d[u+5][GM]=0;q.push_back({u,0});
    auto rel=[&](int v,int g,int w,int cost){ // 目標 (v,g)
      g=max(-GM,min(GM,g)); int nd=w+cost; if(nd<d[v+5][g+GM]){d[v+5][g+GM]=nd; if(cost)q.push_back({v,g});else q.push_front({v,g});}};
    auto add=[&](int v,int g,int dl,int w,int cost){ // 和に dl を足す。端の値は「それ以上／以下」
      rel(v,g+dl,w,cost);
      if(g==-GM&&dl>0)for(int x=-GM;x<-GM+dl;x++)rel(v,x,w,cost);
      if(g==GM&&dl<0)for(int x=GM;x>GM+dl;x--)rel(v,x,w,cost);};
    while(!q.empty()){auto[v,g]=q.front();q.pop_front();int w=d[v+5][g+GM];
      if(v>-5)add(v-1,g,v-1-L,w,0);
      if(v<=-2&&v+1<=H)add(v+1,g,v+1-L,w,(Z>>(v+1+5))&1);
      if(v==-1&&H>=0){int c=(Z>>5)&1; if(H==0)add(0,g,-L,w,c); else {int from=(g==GM||g==-GM)?-GM:g-L; for(int x=min(from,GM);x<=GM;x++)rel(0,x,w,c);}}
      if(v==-5){int c=Z&1; int dl=(-6-L)+(-5-L); int to=(g==-GM)?GM:g+dl; to=(g==GM)?GM:to; if(g==-GM)to=-GM+0; for(int x=-GM;x<=max(to,-GM);x++)rel(-5,x,w,c);}
    }
    for(int g=0;g<=2*GM;g++)O[g]=(uint8_t)min(255,d[L+5][g]);
  }
  // 窓 [σ,r), r=f_{h+2}-1 は高さ h+1。σ は h。和（h 基準）= -1、高さ <= h+1、h-2 を通る（Lemma C）
  for(int h=-5;h<=-1;h++)for(int Z=0;Z<64;Z++){
    static int d[2][7][2*GM+1]; for(auto&a:d)for(auto&r:a)for(int&x:r)x=255;
    deque<array<int,3>> q; d[0][h+1+5][GM]=0;q.push_back({0,h+1,0});
    auto rel=[&](int f,int v,int g,int w,int c){ if(v==h-2)f=1; g=max(-GM,min(GM,g)); int nd=w+c; if(nd<d[f][v+5][g+GM]){d[f][v+5][g+GM]=nd; if(c)q.push_back({f,v,g});else q.push_front({f,v,g});}};
    auto add=[&](int f,int v,int g,int dl,int w,int c){rel(f,v,g+dl,w,c);
      if(g==-GM&&dl>0)for(int x=-GM;x<-GM+dl;x++)rel(f,v,x,w,c);
      if(g==GM&&dl<0)for(int x=GM;x>GM+dl;x--)rel(f,v,x,w,c);};
    while(!q.empty()){auto a=q.front();q.pop_front();int f=a[0],v=a[1],g=a[2],w=d[f][v+5][g+GM];
      if(v>-5)add(f,v-1,g,v-1-h,w,0);
      if(v+1<=min(h+1,0)&&v>=-5)add(f,v+1,g,v+1-h,w,(Z>>(v+6))&1);
      if(v==-5){int c=Z&1; int base=(-6-h)+(-5-h); // j=0: ちょうど base。 j>=1: base-2(6+h)... 以下
        int f1=f|(h-2==-6?1:0); add(f1,-5,g,base,w,c);
        int f2=f|(h-2>=-7?1:0); int b2=base+2*(-6-h)-1; int to=(g==GM)?GM:g+b2; for(int x=-GM;x<=max(-GM,to);x++)rel(f2,-5,x,w,c); }
    }
    WT[h+5][Z]=(uint8_t)min(255,weak?min(d[0][h+5][GM-1],d[1][h+5][GM-1]):d[1][h+5][GM-1]);
  }
}
// ---------- 値の下限と切り方 ----------
struct Cost{int b[6];int rest,tot,PH;};
static void cost(const S&s,Cost&C){
  int PH=-9; for(int i=0;i<s.nreq;i++)PH=max<int>(PH,s.rq[i].L);
  for(int h=-5;h<=-1;h++)if(s.need>>IX(h)&1)PH=max(PH,h);
  if(!s.dx)PH=max(PH,0); if(!s.dy)PH=max(PH,1);
  C.PH=PH; C.rest=s.mm;
  for(int h=-5;h<=0;h++){int i=IX(h),b;
    if(!inQ(h-1))b=s.c[i];
    else{int pp=PH>=h+1?s.m[i]:s.p[i]; int cert=((s.bo>>i)&1)||(h==-1&&!inQ(-1)); b=max(s.c[i]-2,pp+3*s.m0[i]+cert);}
    C.b[i]=b; if(h<0)C.rest+=b;}
  C.tot=C.b[5]+max(useS?3:0,C.rest);
  if(sQ>=0&&ORD=='M'){int P=s.frozen?s.P:s.c[0]+s.c[1]+s.c[2]+s.c[3]+s.c[4]+s.c[5]; C.tot=max(C.tot,P+sQ);}
}
static inline F vform(const S&s,int L,const F&Nr,const F&Ur){F v; v.k=s.U.k-Ur.k-L*(s.N.k-Nr.k)+1; for(int i=0;i<MV;i++)v.c[i]=s.U.c[i]-Ur.c[i]-L*(s.N.c[i]-Nr.c[i]); return v;}
static inline int tmin(int H,int L,int u,int Z,int glo,int ghi){
  glo=max(-GM,min(GM,glo));ghi=max(-GM,min(GM,ghi)); const uint8_t*t=TB[min(H,1)+4][L+5][u+5][Z]; int r=255; for(int g=glo;g<=ghi;g++)r=min<int>(r,t[g+GM]); return r;}
static bool cutState(const S&s,Cost&C){
  cost(s,C); if(C.tot>=K)return true;
  if(!s.dx&&s.H<0)return true; if(!s.dy&&s.H<1)return true;
  int baseSl[6]; for(int h=-5;h<=0;h++){int i=IX(h); int may; if(h==0)may=!s.dx; else if(s.Bu>>i&1)may=0; else may=inQ(h)||h<=-2;
    baseSl[i]=C.b[i]-s.c[i]+(inQ(h-1)?2:0)+may;}
  int base=C.b[5]+C.rest;
  auto test=[&](int L,auto&&g)->bool{ // 義務の高さ L より下で h-1∈Q なら余りは 0
    int sl[6],mx=0; for(int h=-5;h<=0;h++){sl[IX(h)]=(!weak&&h<L&&inQ(h-1))?0:baseSl[IX(h)];mx=max(mx,sl[IX(h)]);}
    for(int v=0;v<=mx;v++){int Z=0,sum=0;bool nw=false;for(int i=0;i<6;i++)if(sl[i]<=v){Z|=1<<i;sum+=sl[i];if(sl[i]==v)nw=true;} if(!nw)continue;
      int d=g(Z); if(d>=255)return true; if(base+d-sum>=K)return true;}
    return false;};
  for(int i=0;i<s.nreq;i++){const Req&r=s.rq[i]; if(r.L>s.H)return true; F v=vform(s,r.L,r.N,r.U); int lo,hi; rng(s,v,lo,hi);
    if(r.isB){ if(lo>0)return true; int n=hi>=0?0:-hi; int h1=r.L+1; if(n>0&&s.H<h1)return true; if(base+n-baseSl[IX(h1)]>=K)return true; }
    if(test(r.L,[&](int Z){return tmin(s.H,r.L,s.u,Z,-hi,-lo);}))return true; }
  for(int h=-5;h<=-1;h++)if(s.need>>IX(h)&1){
    if(s.H<h)return true;
    bool c1=false;int lo=0,hi=0; if(s.u<h+2&&(h+2<=0||s.seen1)){c1=true; F v=vform(s,h,s.aN[IX(h+2)],s.aU[IX(h+2)]); rng(s,v,lo,hi);}
    bool c2=s.H>=h+2;
    if(!c1&&!c2)return true;
    if(test(h,[&](int Z){int r=255; if(c1)r=tmin(min<int>(s.H,h+1),h,s.u,Z,-hi,-lo);
        if(c2){int w=WT[h+5][Z]; if(w<255){for(int q=s.u+1;q<=min(h+2,0);q++)w+=(Z>>IX(q))&1; r=min(r,w);}} return r;}))return true;
  }
  return false;
}
// x-6 の窓（生き残りになる状態だけ）
struct DB{int idx; bool single; F j,b;}; static vector<DB> deepB; static int visF; // visF: 一番左の x-4 への訪問の deepB 位置
static int intSolve(S&s,int&budget);
static bool windowCut(const S&s,const Cost&C,S&out){
  out=s; if(noWin||!inQ(-6))return false;
  int p=s.p[0]+3*s.m0[0]; // p[0]: 一番左の x-4 以上の訪問より後の x-5 からの下り
  int n=s.m[0]-s.p[0]; if(n<1)return false;
  int rho=K-1-(C.b[5]+C.rest-s.mm-C.b[0]);   // mm は x-5 にあるかもしれないので数えない
  if(rho<p)return true;
  if(rho==p&&s.c[0]>rho&&s.m[0]+3*s.m0[0]>rho){
    if(n>3)return true;
    int cnt=(int)deepB.size()-visF; // F より前に読んだ深いブロック
    // ちょうど1つまで (2,4)、ほかは単独
    vector<int> multi; for(int i=visF;i<(int)deepB.size();i++)if(!deepB[i].single)multi.push_back(i); (void)cnt;
    if(multi.size()>1)return true;
    if(multi.size()==1){ F e=deepB[multi[0]].j; e.k-=2; if(!addEq(out,e))return true; e=deepB[multi[0]].b; e.k-=4; if(!addEq(out,e))return true; }
  }
  return false;
}
static int intSolve(S&s,int&budget){ // 1 解あり 0 なし -1 不明
  if(--budget<0)return -1; if(!propagate(s))return 0; if(s.neq>=2&&!lpFeasible(s))return 0;
  int b=-1;ll br=0; for(int i=0;i<s.nv;i++)if(s.lb[i]!=s.ub[i]){bool in=false;for(int e=0;e<s.neq;e++)if(s.eq[e].c[i])in=true; if(!in)continue; ll r=(ll)s.ub[i]-s.lb[i]; if(b<0||r<br){b=i;br=r;}}
  if(b<0)return 1; 
  S a=s; a.ub[b]=a.lb[b]; int r=intSolve(a,budget); if(r==1){s=a;return 1;}
  S c=s; c.lb[b]++; int q=intSolve(c,budget); if(q==1){s=c;return 1;} if(r<0||q<0)return -1; return 0;
}
static map<string,ll> survInfo; static string firstSurv;
static void describe(const S&s,const Cost&C,int st){
  string o="cost="+to_string(C.tot)+" int="+to_string(st)+" [右から] "; char b[128];
  for(int i=0;i<nlg;i++){LogE&l=lg[i]; auto V=[&](int v){return v<0?0:s.lb[v];};
    if(l.kind==0)sprintf(b,"%d%s%c%s ",l.h,"",l.ch=='-'?' ':l.ch,""); 
    else if(l.kind==1)sprintf(b,"deep(j=%d,b=%d) ",V(l.v1),l.v1<0?0:V(l.v1)+2*V(l.v2));
    else if(l.kind==2)sprintf(b,"high(a=%d%s) ",V(l.v1),l.ch=='*'?"*":"");
    else sprintf(b,"{%d:%d,%d} ",l.kind,V(l.v1),V(l.v2)); o+=b;}
  o+="| c="; for(int i=0;i<6;i++)o+=to_string(s.c[i])+(i<5?",":""); o+=" mm="+to_string(s.mm); o+=" bound=";for(int i=0;i<6;i++)o+=to_string(C.b[i])+(i<5?",":"");
  if(firstSurv.empty())firstSurv=o; if(verbose)puts(o.c_str());
}
static void dfs(const S&s);
static void visit(S&s){ // 新しい状態: 切るか、生き残りか、先へ
  if(aborted||(stopFirst&&found))return;
  if(TR){ if(!trErr.empty())return; trSteps++; }
  Cost C; if(cutState(s,C)){ if(TR&&trErr.empty())trErr="cut at u="+to_string(s.u)+" tt="+to_string(s.tt)+" cost="+to_string(C.tot)+" K="+to_string(K); return; }
  nodes++; if(nodeLimit>0&&nodes>nodeLimit){aborted=true;return;}
  if(s.nreq==0&&s.need==0&&s.dx&&s.dy){
    S o; if(windowCut(s,C,o)){ if(TR&&trErr.empty())trErr="window cut"; return; }
    int bud=3000; int st=intSolve(o,bud); if(st==0){ if(TR)trErr="intSolve says none"; return; }
    if(TR)trReached=true; surv++; found=true; describe(o,C,st); return; }
  dfs(s);
}
static void rmReq(S&s,int i){for(int j=i+1;j<s.nreq;j++)s.rq[j-1]=s.rq[j]; s.nreq--;}
static void settle(S&s,int from){ // 今の明示時刻の高さの請求を閉じる
  for(int i=from;i<s.nreq;i++){ if(s.rq[i].L!=s.u)continue; F v=vform(s,s.rq[i].L,s.rq[i].N,s.rq[i].U); int lo,hi; rng(s,v,lo,hi);
    if(lo>0||hi<0)continue;
    if(lo==0&&hi==0){rmReq(s,i);i--;continue;}
    bool tz=TR&&ev(v,s.nv)==0;
    if(!TR||tz){S c=s; if(addEq(c,v)){rmReq(c,i);settle(c,i);} else if(TR&&trErr.empty())trErr="addEq infeasible (settle)";}
    if(TR&&tz)return; }
  visit(s);
}
static void pushT(S&s,int h){ // 明示時刻 h を1つ左に足す（N,U,path,p）
  s.nxt=s.u; s.u=h; s.N.k+=1; s.U.k+=h; if(plen>=4096)exit(8); path_[plen].h=h;path_[plen].N=s.N;path_[plen].U=s.U;plen++;
  for(int q=-5;q<h;q++)s.p[IX(q)]=s.m[IX(q)];
}
static void addReq(S&s,int L,bool B,const F&N,const F&U){ if(s.nreq>=MR){fprintf(stderr,"too many req\n");exit(9);} Req&r=s.rq[(int)s.nreq++]; r.L=L;r.isB=B;r.N=N;r.U=U; }
// 高さ h からの下り（s は時刻 t まで読んだ状態）に電荷 ch を付け、A の証人で枝分かれする
static void chargeDown(S s,int h,char ch,bool Acertain,int endIdx){
  int i=IX(h); s.m[i]++;
  if(ch=='u'){s.c[i]+=4;s.m0[i]++;} else if(ch=='a'||ch=='b')s.c[i]+=1;
  bool A=ch=='a'||ch=='d',B=ch=='b'||ch=='d';
  if(B&&h<0){ s.Bu|=1<<i; if(ch=='b')s.bo|=1<<i; if(ch=='d'&&(s.need>>i&1))s.need&=~(1<<i); s.H=min<int>(s.H,h+1);
    if(h+2<=0||s.seen1)addReq(s,h,true,s.aN[IX(h+2)],s.aU[IX(h+2)]); }
  if(A&&h-2>=LO&&!Acertain){
    for(int q=s.ai[i]+1;q<endIdx;q++)if(path_[q].h==h-2){ // r=ai[i] より左、t より右
      F v; const F&Nr=s.aN[i],&Ur=s.aU[i]; v.k=path_[q].U.k-Ur.k-(h-2)*(path_[q].N.k-Nr.k)+1; for(int z=0;z<MV;z++)v.c[z]=path_[q].U.c[z]-Ur.c[z]-(h-2)*(path_[q].N.c[z]-Nr.c[z]);
      int lo,hi;rng(s,v,lo,hi); if(lo>0||hi<0)continue; bool tz=TR&&ev(v,s.nv)==0; if(TR&&!tz)continue;
      S c=s; if(addEq(c,v))settle(c,0); else if(TR&&trErr.empty())trErr="addEq infeasible (inner)"; if(TR)return; if(stopFirst&&found)return; }
    addReq(s,h-2,false,s.aN[i],s.aU[i]);
  }
  settle(s,0);
}
static bool certainA(const S&s,int h,int endIdx){ if(h-2<LO)return false; int i=IX(h);
  for(int q=s.ai[i]+1;q<endIdx;q++)if(path_[q].h==h-2){F v;const F&Nr=s.aN[i],&Ur=s.aU[i]; v.k=path_[q].U.k-Ur.k-(h-2)*(path_[q].N.k-Nr.k)+1; for(int z=0;z<MV;z++)v.c[z]=path_[q].U.c[z]-Ur.c[z]-(h-2)*(path_[q].N.c[z]-Nr.c[z]); int lo,hi;rng(s,v,lo,hi); if(lo==0&&hi==0)return true;}
  return false; }
static void charges(const S&s,int h,bool fUp,int endIdx){ // h<=-1。s は t を足したあと（u=h）
  int i=IX(h); bool cer=certainA(s,h,endIdx), drop=h-2<LO; string opt;
  bool canB=!(s.Bu>>i&1)&&(h<=-2||s.seen1||ORD=='X'); 
  bool dOK=canB&&(inQ(h)?!fUp:(fUp&&h<=-2));
  bool bOK=canB&&!inQ(h)&&(!cer||weak);
  // A の証人が見えない高さ (h-2<LO) では u は a に、b は（許されるなら）d に含まれる
  if(dOK)opt+='d'; opt+='a'; if(bOK&&!(drop&&dOK))opt+='b'; if(!cer&&!drop)opt+='u';
  char want=0; if(TR){want=CH[s.tt]; if(drop&&want=='u')want='a'; if(drop&&want=='b'&&dOK)want='d'; if(opt.find(want)==string::npos){trErr=string("charge not offered ")+want+" at h="+to_string(h);return;}}
  for(char c:opt){ if(TR&&c!=want)continue; lg[nlg++]={0,(int8_t)h,c,0,0}; chargeDown(s,h,c,cer,endIdx); nlg--; if(stopFirst&&found)return; }
}
static void setArr(S&s,int h){s.aN[IX(h)]=s.N;s.aU[IX(h)]=s.U;s.ai[IX(h)]=plen-1;}
// N に cn*v、U に cu*v
static inline void av(S&s,int v,int cn,int cu){s.N.c[v]+=cn;s.U.c[v]+=cu;}
static void highBlockTR(const S&s,int endt,int&a,int&bb,int&k,int&start){ // [start,endt] が高いブロック
  int q=endt; while(q>=0&&W[q]>=0)q--; start=q+1; a=bb=0;k=0; bool sn=false; for(int i=start;i<=endt;i++){ if(i<endt||true){ if(W[i]==1&&i+1<=endt+1&&W[i+1]==0)a++; if(W[i]==2)bb++; } if(W[i]==2&&!sn){sn=true;k=a;} }
}
static void afterUpToBlock(S&s){ // ブロック先頭（高さ x）まで読んだ。次は上りの逆だけ
  visit(s);
}
// 終わりの下り（高さ x、電荷 ch、dxHere なら d_x）を持つ高いブロックを足す
static void prependHigh(const S&s0){
  int ta=0,tb=0,tk=0,st=0; if(TR){highBlockTR(s0,s0.tt-1,ta,tb,tk,st); if(st==0&&trErr.empty()){trErr="word starts in a high block before survivor";return;}}
  bool fUp=s0.nxt==0;
  int maxk=s0.H>=2?2:(s0.H>=1?1:0);
  bool Breq=false; for(int i=0;i<s0.nreq;i++)if(s0.rq[i].isB)Breq=true; if(Breq)maxk=0;
  for(int typ=0;typ<=maxk;typ++){ // 0: a=0, 1: a>=1,b'=0, 2: b'>=1
    if(TR){int w=tb>0?2:(ta>0?1:0); if(w!=typ)continue;}
    // 終わりの下りの種類
    string opt="au"; if(ORD=='M'&&!s0.dx&&typ<2&&fUp)opt="dau";
    bool cer=certainA(s0,0,plen); if(cer){opt.erase(opt.find('u'),1); }
    for(char ch:opt){
      if(TR){char w=(ORD=='M'&&s0.tt-1==trDx)?'d':CH[s0.tt-1]; if(w!=ch){ if(opt.find(w)==string::npos)trErr=string("x-charge not offered ")+w; continue;}}
      for(int dyin=0;dyin<=((ORD=='R'&&!s0.dy&&typ==1)?1:0);dyin++){
        int kk=0; if(TR){ bool in=ORD=='R'&&!s0.dy&&trDy>=st&&trDy<s0.tt-1; if(in!=(bool)dyin)continue; if(dyin)kk=(trDy-st+1)/2; }
        S s=s0; int svl=nlg; int endIdx=plen;
        s.nxt=s.u; s.u=0; s.tt=TR?st:0;
        // 終わりの時刻（下り）
        s.N.k+=1; for(int q=-5;q<0;q++)s.p[IX(q)]=s.m[IX(q)];
        lg[nlg++]={0,0,ch,0,0};
        // A の請求は r だけで決まるので先に電荷を処理してからブロックを延ばしてよいが、
        // 閉じる判定は高さ x では起きない（L<=x-1）。
        if(ch=='u'){s.c[5]+=4;s.m0[5]++;}else if(ch=='a')s.c[5]+=1; s.m[5]++;
        F Ndx=s.N,Udx=s.U; int av1=-1;
        if(typ==0){ lg[nlg++]={2,0,' ',-1,-1}; }
        else if(typ==1&&!dyin){ av1=newVar(s,1,INF,ta); av(s,av1,2,1); lg[nlg++]={2,0,' ',av1,-1}; }
        else if(typ==1){ // a=k+1+s
          int k=newVar(s,1,INF,kk),z=newVar(s,0,INF,ta-1-kk); av(s,k,2,1);av(s,z,2,1); s.N.k+=2;s.U.k+=1;
          // 請求 (x-1, V=3k+1) をブロック先頭で: V=U-Ur+(N-Nr)+1 (L=-1) なので Ur=U-?; Nr,Ur は時刻 d_y+1 のもの = 先頭 - (2k times, sum k)
          F Nr=s.N,Ur=s.U; Nr.c[k]-=2; Ur.c[k]-=1; addReq(s,-1,false,Nr,Ur); s.dy=true; lg[nlg++]={5,0,' ',k,z}; }
        else { // a=k+1+z
          int k=newVar(s,0,INF,tk),z=newVar(s,0,INF,ta-tk-1),b=newVar(s,1,INF,tb);
          // N=(a+1)+(a+b)+b, U=(a+b)+2b ; +1 済み
          s.N.k+=2;s.U.k+=1; av(s,k,2,1);av(s,z,2,1);av(s,b,2,3);
          F Nr=s.N,Ur=s.U; Nr.k-=1;Nr.c[k]-=2;Ur.c[k]-=1; s.aN[IX(2)]=Nr;s.aU[IX(2)]=Ur;s.ai[IX(2)]=plen-1; s.seen2=true;
          lg[nlg++]={6,0,' ',k,b};
        }
        bool ok=true;
        if(typ>=1){ s.p[5]=s.m[5]; s.seen1=true; s.aN[IX(1)]=s.N;s.aU[IX(1)]=s.U;s.ai[IX(1)]=plen-1; }
        // (3.2) d_y の直前が x のとき: s=t0+2k+1 で Σ_[s,d_y)(u-1) <= -1
        if(typ==2&&s.dyx){ F e; for(int z=0;z<MV;z++)e.c[z]=s.aU[7].c[z]-s.aN[7].c[z];
          e.k=(s.aU[7].k-1)-(s.aN[7].k-1)+1; ll v=TR?-ev(e,s.nv):0; int sl=newVar(s,0,INF,v); e.c[sl]=1; ok=addEq(s,e); }
        auto openAx=[&](S&s2){ // x からの下りの A（L=x-2）。内側の証人の候補も見る
          if(ch=='u'||cer){visit(s2);return;}
          for(int q=s0.ai[5]+1;q<endIdx;q++)if(path_[q].h==-2){F v;const F&Nr=s0.aN[5],&Ur=s0.aU[5];v.k=path_[q].U.k-Ur.k+2*(path_[q].N.k-Nr.k)+1;for(int z=0;z<MV;z++)v.c[z]=path_[q].U.c[z]-Ur.c[z]+2*(path_[q].N.c[z]-Nr.c[z]);
            int lo,hi;rng(s2,v,lo,hi);if(lo>0||hi<0)continue;bool tz=TR&&ev(v,s2.nv)==0;if(TR&&!tz)continue;
            S c=s2;if(addEq(c,v))visit(c);else if(TR&&trErr.empty())trErr="addEq infeasible (x)"; if(TR)return;}
          addReq(s2,-2,false,s0.aN[5],s0.aU[5]); visit(s2); };
        if(ok&&ch=='d'){ // d_x（順序 M）
          s.dx=true; s.H=min<int>(s.H,1); s.frozen=true; s.P=s.c[0]+s.c[1]+s.c[2]+s.c[3]+s.c[4]+s.c[5];
          int tj=0; // 窓 [σ,d_x) の up-dip の数
          // V = Σ_[d_x, ·)(u-x)+j+1
          if(s.seen2){ F e; for(int z=0;z<MV;z++)e.c[z]=Udx.c[z]-s.aU[7].c[z]; e.k=Udx.k-s.aU[7].k+1;
            if(TR)tj=(int)-ev(e,s.nv);
            if(typ==1){int j=newVar(s,0,INF,tj),z=newVar(s,0,INF,ta-tj); e.c[j]=1; F g;fz(g);g.c[av1]=1;g.c[j]=-1;g.c[z]=-1; ok=addEq(s,g);}
            else if(TR&&tj!=0)trErr="j!=0 at single visit";
            if(ok)ok=addEq(s,e); if(ok)openAx(s); else if(TR&&trErr.empty())trErr="3.1 infeasible"; }
          else { // (3.3)
            int tnx=0,tmm=0; ll tz1=0; F e=Udx; e.k+=1;
            if(TR){ int n=0; while(W[n]!=2)n++; int r=n-1; int sg=-1; ll sum=0; for(int q=r-1;q>=0;q--){sum+=W[q]; if(W[q]==0&&sum==-1)sg=q;} 
              if(sg<0||sg>trDx){trErr="no sigma for d_x";} tj=(trDx-sg)/2;
              for(int q=trDy+2;q<r;q++)if(W[q+1]<W[q]){ if(W[q]==0)tnx++; else if(W[q]<0&&W[q]>=-5)tmm++; } }
            if(typ==1){int j=newVar(s,0,INF,tj),z=newVar(s,0,INF,ta-tj); e.c[j]=1; F g;fz(g);g.c[av1]=1;g.c[j]=-1;g.c[z]=-1; ok=addEq(s,g); if(!ok&&TR)trErr="3.3 j";}
            else if(TR&&tj!=0)trErr="j!=0 single 3.3";
            for(int nx=0;ok&&nx<K;nx++)for(int mm=0;mm<=(nx?5:0);mm++){
              if(TR&&(nx!=tnx||mm!=min(5,tmm)))continue;
              S n=s; n.c[5]+=nx;n.m[5]+=nx;n.p[5]+=nx;n.mm+=mm;n.P+=nx+mm;
              Cost C;cost(n,C);if(C.tot>=K){if(TR)trErr="3.3 cost";break;}
              bool o2=true; if(mm<5){ // V+slack = U,  slack>=1（n_x>=1）/ V+p=0
                F g=e; g.k-= nx? nx+(mm+1)*(mm+1)-1 : 0; tz1=TR?-ev(g,n.nv):0; int z=newVar(n,nx?1:0,INF,tz1); g.c[z]=1; o2=addEq(n,g);} 
              if(o2)openAx(n); else if(TR&&trErr.empty())trErr="3.3 infeasible";
            }
            if(TR&&trErr.empty()&&!trReached)trErr="3.3 branch missing";
          }
        } else if(ok) openAx(s);
        else if(TR&&trErr.empty())trErr="3.2 infeasible";
        nlg=svl; if(stopFirst&&found)return;
      }
    }
  }
}
static void prependDeep(const S&s0){
  int tj=0,tb=0,st=0; if(TR){int q=s0.tt-1;while(q>=0&&W[q]<LO){tb+=LO-1-W[q];q--;} if(q<0){trErr="word starts in a deep block before survivor";return;} tj=(s0.tt-q-2)/2; st=q;}
  for(int big=0;big<=1;big++){ if(TR&&big!=(tj>0))continue;
    S s=s0; int svl=nlg,svp=plen; DB d; d.single=!big; fz(d.j);fz(d.b); s.N.k+=1;s.U.k+=LO-1;
    if(big){int j=newVar(s,1,INF,tj),B=newVar(s,0,INF,(tb-tj)/2,j); if(TR&&((tb-tj)%2||(tb-tj)/2>tj*(tj-1)/2))trErr="deep shape";
      av(s,j,2,2*(LO-1)-1);av(s,B,0,-2); d.j.c[j]=1;d.b.c[j]=1;d.b.c[B]=2; lg[nlg++]={1,0,' ',j,B};}
    else lg[nlg++]={1,0,' ',-1,-1};
    deepB.push_back(d); s.tt=st; 
    s.N.k+=1;s.U.k+=LO; s.nxt=LO-1;s.u=LO; int endIdx=plen; path_[plen].h=LO;path_[plen].N=s.N;path_[plen].U=s.U;plen++;
    charges(s,LO,!big,endIdx);
    plen=svp;nlg=svl;deepB.pop_back(); if(stopFirst&&found)return; }
}
static void dfs(const S&s){
  int pred=TR?W[s.tt-1]:99; if(TR&&s.tt<=0){trErr="start of word without survivor";return;}
  // B の請求が開いている間は up-dip だけ
  bool noUp=false,noDown=false; for(int i=0;i<s.nreq;i++)if(s.rq[i].isB){ if(s.u==s.rq[i].L)noUp=true; else if(s.u==s.rq[i].L+1)noDown=true; else {if(TR)trErr="B window left";return;} }
  if(TR){ if(pred<s.u&&noUp){trErr="noUp";return;} if(pred>s.u&&noDown){trErr="noDown";return;} }
  if(!noDown&&s.u<=-2&&s.u+1<=s.H&&(!TR||pred==s.u+1)){
    S n=s; int svp=plen,endIdx=plen; bool fUp=s.nxt==s.u+1; int h=s.u+1; pushT(n,h); n.tt=s.tt-1; int sv=visF; if(h==-4)visF=deepB.size(); charges(n,h,fUp,endIdx); plen=svp; visF=sv; if(stopFirst&&found)return; }
  if(!noDown&&s.u==-1&&s.H>=0&&(!TR||pred==0)) { prependHigh(s); if(stopFirst&&found)return; }
  if(!noUp&&s.u>LO&&(!TR||pred==s.u-1)){
    S n=s; int svp=plen; int h=s.u-1; pushT(n,h); setArr(n,s.u); n.tt=s.tt-1; int sv=visF; if(h==-4)visF=deepB.size(); lg[nlg++]={0,(int8_t)h,'-',0,0}; settle(n,0); nlg--; plen=svp; visF=sv; if(stopFirst&&found)return; }
  if(!noUp&&s.u==LO&&(!TR||pred==LO-1)) prependDeep(s);
  if(TR&&trErr.empty()&&!trReached)trErr="no move matched";
}
static void initState(S&s){memset(&s,0,sizeof s); for(int i=0;i<8;i++)s.ai[i]=-1; memset(s.par,-1,sizeof s.par);}
static void run(){
  nodes=surv=0;found=aborted=false;plen=0;nlg=0;deepB.clear();visF=0;firstSurv.clear();trReached=false;trErr.clear();trSteps=0;
  S s; initState(s); F z; fz(z);
  for(int h=-5;h<=-1;h++)if(inQ(h)&&!(h==-1&&ORD=='X'))s.need|=1<<IX(h);
  if(ORD!='M'){ // d_x から
    s.dx=true; s.dy=ORD!='R'; int ta=0,tb,tk,st=0; if(TR)highBlockTR(s,trDx,ta,tb,tk,st);
    s.m[5]=1; s.H=1; s.u=0;s.nxt=-1; s.N.k=1; s.U.k=0; addReq(s,-2,false,z,z); s.tt=st;
    if(!TR||ta==0){S n=s; lg[nlg++]={2,0,'*',-1,-1}; visit(n); nlg--;}
    if((!TR||ta>0)&&!(stopFirst&&found))for(int dyin=0;dyin<=(ORD=='R');dyin++){
      if(TR){bool in=ORD=='R'&&trDy>=st&&trDy<trDx; if(in!=(bool)dyin)continue;}
      S n=s; if(!dyin){int a=newVar(n,1,INF,ta);av(n,a,2,1);lg[nlg++]={2,0,'*',a,-1};}
      else{int kk=TR?(trDy-st+1)/2:0; int k=newVar(n,1,INF,kk),y=newVar(n,0,INF,ta-1-kk);av(n,k,2,1);av(n,y,2,1);n.N.k+=2;n.U.k+=1; F Nr=n.N,Ur=n.U;Nr.c[k]-=2;Ur.c[k]-=1;addReq(n,-1,false,Nr,Ur);n.dy=true;lg[nlg++]={5,0,'*',k,y};}
      n.p[5]=n.m[5];n.seen1=true;n.aN[IX(1)]=n.N;n.aU[IX(1)]=n.U; visit(n); nlg--; if(stopFirst&&found)break; }
  } else { // d_y から
    s.dx=false;s.dy=true;s.H=2;s.N.k=1;s.U.k=1; addReq(s,-1,false,z,z); s.u=0;s.nxt=1; s.seen1=true;
    int ta=0,tb=0,tk=0,st=0,tc=0; if(TR){highBlockTR(s,trDy-1,ta,tb,tk,st); tc=tb==0?1:(ta==tk?2:(W[trDy-1]==0?3:4)); s.tt=st;}
    for(int cs=1;cs<=4;cs++){ if(TR&&tc!=cs)continue; S n=s; n.N.k+=1; int sv=nlg; // 最初の 1: x が1回
      n.dyx=(cs==1||cs==3);
      if(cs==1){int a=newVar(n,0,INF,ta);av(n,a,2,1);lg[nlg++]={2,0,'y',a,-1};}
      else { int k=newVar(n,0,INF,tk); int b=newVar(n,cs==4?2:1,INF,tb); av(n,k,2,1);av(n,b,2,3);
        if(cs==3){int y=newVar(n,0,INF,ta-tk-tb-1);av(n,y,2,1);av(n,b,2,1);n.N.k+=2;n.U.k+=1;}
        if(cs==4){int y=newVar(n,0,INF,ta-tk-1);av(n,y,2,1);n.N.k+=2;n.U.k+=1;}
        n.seen2=true; F Nr=n.N,Ur=n.U;Nr.k-=1;Nr.c[k]-=2;Ur.c[k]-=1;n.aN[7]=Nr;n.aU[7]=Ur;n.ai[7]=0; lg[nlg++]={(int8_t)(cs+10),0,' ',k,b}; }
      n.aN[6]=n.N;n.aU[6]=n.U; visit(n); nlg=sv; }
  }
}
#ifndef CHECK
int main(int ac,char**av_){
  // indep1 順序 K Q(例 -6,-5 / none) S(0/1) [s_Q] [v]
  if(ac<5){fprintf(stderr,"usage: indep1 M|R|X K Q S(0|1) [sQ|-] [v]\n");return 1;}
  ORD=av_[1][0];K=atoi(av_[2]); Q=0; string q=av_[3]; if(q[0]=='#')Q=atoi(q.c_str()+1); else if(q!="none"){char*p=strdup(av_[3]);for(char*t=strtok(p,",");t;t=strtok(0,","))Q|=1<<(atoi(t)+6);}
  useS=atoi(av_[4]); if(ac>5&&av_[5][0]!='-')sQ=atoi(av_[5]); if(ac>6)verbose=true; stopFirst=ORD=='X'; if(getenv("LIM"))nodeLimit=atoll(getenv("LIM"));
  if(sQ>=0&&(inQ(-1)||ORD!='M')){fprintf(stderr,"s_Q は順序 M、x-1 ∉ Q だけ\n");return 1;}
  weak=getenv("WEAK")!=nullptr; noWin=getenv("NOWIN")!=nullptr; buildTables(); clock_t t0=clock(); run(); string qs="{";for(int h=-6;h<=-1;h++)if(inQ(h))qs+=(qs.size()>1?",":"")+to_string(h);qs+="}";
  printf("%s%c K=%d Q=%s S=%d s=%s surv=%s%lld nodes=%lld t=%.1f%s\n",(string(weak?"weak ":"")+(noWin?"nowin ":"")).c_str(),ORD,K,qs.c_str(),(int)useS,sQ>=0?to_string(sQ).c_str():"-",stopFirst&&found?">=":"",surv,nodes,(double)(clock()-t0)/CLOCKS_PER_SEC,aborted?" ABORTED":"");
  if(found)printf("  # %s\n",firstSurv.c_str());
}
#endif
