// (B_1°) の後ろ向き探索（b2/back/back.cpp の g=1 版）。証明の本文は ../proof.md。
// 使い方: ./back1 M|R|X K Q [nolowS] [maxprint] [s_Q]   y = x+1、x−1 ∉ T_1、Σ_{x−5}^{x} c′ ≥ K を示す（生き残り 0 なら証明）。Q は "-6,-1" の形、"-" は空。
// M: d_x < d_y（d_y から読む）。R: d_y < d_x（d_x から読む）。X: d_x から読み、d_y のことは何も使わない（生き残り 0 なら M・R の両方が済む。proof.md §4a）。
// 高さは x からの差で表す。x+1..y−1 と x−1（g≥2 のとき）は T_1 に入らない。
#include <cstdio>
#include <cstddef>
#include <cstdlib>
#include <cstring>
#include <algorithm>
using namespace std;
#ifndef NVV
#define NVV 40
#endif
const int NEQ=16, NV=NVV, INF=1<<28, LO=-5, OF=8;
const char*QS=""; int SQ=0; /* s_Q: X で示した、d_x までの分だけの下限（M で使う。0 なら使わない） */ bool REV,ONE; int g,Y,K,useS=1,maxprint=20; bool Q[20]; // Q[h+OF]
// 語をなぞる検査（-DGUIDE）: 本物の語の動きと払いだけを許して、枝が切られないかを見る
#ifdef GUIDE
static int gu[9000],gn,gy; static char gw[9000],gk[9000]; // 高さ（x からの差）、文字、下りの払い u/a/b/d
#endif
long long nodes=0,leaves=0,capn=0;
struct E{int c; short v[NV]; };
static inline E add(E a,const E&b,int k=1){a.c+=k*b.c;for(int i=0;i<NV;i++)a.v[i]+=k*b.v[i];return a;}
struct R{E V;int L;bool B;int id;}; // V = Σ_{[t,r)}(u−L)+1、今の先頭 t まで
struct St{ int u,nd; int nv; int lb[NV],ub[NV]; E eq[NEQ]; int ne;
  E A,N; E rA[20],rN[20]; bool rv[20]; R q[24]; int nq; int maxh; int c[20],mm[20],pr[20],U[20],Up[20]; bool bu[20]; int found; int fB; int tseen;
  int ns; int t; int hn, rh[20]; int nd6, dj[NV]; int pk,pd; bool top,hasY,m0; int xl,P; }; // pk: 今読んでいる高い束の、x+2 に初めて届く前の up-dip の数（変数番号、無ければ −1）。pd: 束の先頭から d_y の up-dip までの数（R だけ）。top: x+2 を読んだ。hasY: x+1 を読んだ。m0: M で d_y の直前の時刻が x。xl: d_y より後の、高さ [x−5, x−1] からの下りの数。P: M で d_x を読んだとき、それより後の下りの費用の和（読むまでは使わない）
static struct H{int u;E A,N;} hist[4000]; // 見えている時刻の履歴（深さ優先なので共有の積み重ねでよい）。rh[h] は上り ret[h] を入れたときの長さ
static bool prop0(St&S){ // 区間の伝播
  for(int it=0;it<20;it++){bool ch=false;
      for(int k=0;k<S.nd6;k++)if(S.dj[k]>=0){ int j=S.dj[k],B=j+1; // 深い束: B ≤ j(j−1)/2
        while(S.lb[j]<20000&&(long)S.lb[j]*(S.lb[j]-1)/2<S.lb[B]){S.lb[j]++;ch=true;} if(S.ub[j]<20000){ int m=S.ub[j]*(S.ub[j]-1)/2; if(S.ub[B]>m){S.ub[B]=m;ch=true;} } if(S.lb[j]>S.ub[j]||S.lb[B]>S.ub[B])return false; }
      for(int e=0;e<S.ne;e++){const E&q=S.eq[e]; long lo=q.c,hi=q.c;int il=0,ih=0; 
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i]; if(a<-1e14)il++; else lo+=a; if(b>1e14)ih++; else hi+=b;}
      if((!il&&lo>0)||(!ih&&hi<0))return false;
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i];
        bool af=a>-1e14,bf=b<1e14; // k z = −(残り)
        if(il-(af?0:1)==0){ long rl=lo-(af?a:0); long m=-rl; // k z ≤ m
          if(k>0){long z=m>=0?m/k:-((-m+k-1)/k); if(z<S.ub[i]){if(z<-INF)return false;S.ub[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?((-m)+kk-1)/kk:-(m/kk); if(z>S.lb[i]){if(z>INF/4)return S.ub[i]>=INF||z<=S.ub[i];S.lb[i]=z;ch=true;}} }
        if(ih-(bf?0:1)==0){ long rh=hi-(bf?b:0); long m=-rh; // k z ≥ m
          if(k>0){long z=m>=0?(m+k-1)/k:-((-m)/k); if(z>S.lb[i]){if(z>INF/4)return S.ub[i]>=INF||z<=S.ub[i];S.lb[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?(-m)/kk:-((m+kk-1)/kk); if(z<S.ub[i]){if(z<-INF)return false;S.ub[i]=z;ch=true;}} }
        if(S.ub[i]<INF&&S.lb[i]>S.ub[i])return false; if(S.lb[i]>INF/4)return true; /* 発散: 判定を LP に任せる */
        if(ch)goto nxt; } nxt:; if(ch)break; }
    if(!ch)return true; }
  return true; }
// 式の組が 0 以上の有理数の解を持つか（lb, ub つき）。整数を保つ掃き出しの単体法（Bland の規則、__int128）。解が無いと分かったときだけ false
typedef __int128 LL; static long long lpn=0,lpcut=0,lpof=0;
static void rng(const St&S,const E&q,long&lo,long&hi);
static bool lp(const St&S){ int nv=S.nv,m=S.ne; static LL a[48][120]; int fin[NV],nf=0; for(int i=0;i<nv;i++)if(S.ub[i]<INF)fin[nf++]=i; int M=m+nf,Nn=nv+nf; if(M>44||Nn+M>=119)return true; lpn++;
  for(int r=0;r<M;r++)for(int j=0;j<=Nn+M;j++)a[r][j]=0;
  for(int r=0;r<m;r++){ LL b=-(LL)S.eq[r].c; for(int i=0;i<nv;i++){a[r][i]=S.eq[r].v[i]; b-=(LL)S.eq[r].v[i]*S.lb[i];} a[r][Nn+M]=b; }
  for(int k=0;k<nf;k++){int r=m+k; a[r][fin[k]]=1;a[r][nv+k]=1;a[r][Nn+M]=S.ub[fin[k]]-S.lb[fin[k]];}
  int bs[48]; for(int r=0;r<M;r++){ if(a[r][Nn+M]<0)for(int j=0;j<=Nn+M;j++)a[r][j]=-a[r][j]; a[r][Nn+r]=1; bs[r]=Nn+r; }
  // 目的: 人工変数の和を最小に。z[j] = Σ_r a[r][j]（分母 D 共通）
  static LL z[120]; for(int j=0;j<=Nn+M;j++){z[j]=0; if(j<Nn||j==Nn+M)for(int r=0;r<M;r++)z[j]+=a[r][j];} LL D=1; const LL BIG=(LL)1<<60;
  for(int it=0;it<400;it++){ if(z[Nn+M]==0)return true; int e=-1; for(int j=0;j<Nn;j++)if(z[j]>0){e=j;break;} if(e<0){lpcut++;return false;}
    int l=-1; for(int r=0;r<M;r++)if(a[r][e]>0){ if(l<0){l=r;continue;} LL x=a[r][Nn+M]*a[l][e],y=a[l][Nn+M]*a[r][e]; if(x<y||(x==y&&bs[r]<bs[l]))l=r; } if(l<0){lpof++;return true;}
    LL p=a[l][e]; for(int r=0;r<M;r++)if(r!=l){LL f=a[r][e]; for(int j=0;j<=Nn+M;j++){ a[r][j]=(a[r][j]*p-f*a[l][j])/D; if(a[r][j]>BIG||a[r][j]<-BIG){lpof++;return true;} } }
    LL f=z[e]; for(int j=0;j<=Nn+M;j++){z[j]=(z[j]*p-f*a[l][j])/D; if(z[j]>BIG||z[j]<-BIG){lpof++;return true;}} D=p; bs[l]=e; }
  lpof++; return true; }
static bool prop(St&S){ static int l0[NV],u0[NV]; memcpy(l0,S.lb,sizeof l0);memcpy(u0,S.ub,sizeof u0); if(!prop0(S))return false; if(S.ne<2)return true;
  St&T=S; int l1[NV],u1[NV]; memcpy(l1,S.lb,sizeof l1);memcpy(u1,S.ub,sizeof u1); memcpy(T.lb,l0,sizeof l0);memcpy(T.ub,u0,sizeof u0); bool ok=lp(T); memcpy(S.lb,l1,sizeof l1);memcpy(S.ub,u1,sizeof u1); return ok; }
static void rng(const St&S,const E&q,long&lo,long&hi){lo=hi=q.c; for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; if(k>0){lo+=(long)k*S.lb[i]; hi+=S.ub[i]>=INF?(long)1e12:(long)k*S.ub[i];} else {hi+=(long)k*S.lb[i]; lo-=S.ub[i]>=INF?(long)1e12:(long)-k*S.ub[i];}}}
// 12/22 夜 つっかえぼうの写し（v4solve/cases）: EX = 必ず T_1 に入る高さ（環境変数 EX=-2 か -3、無ければ −99）、EX=−3 なら −2 は T_1 に入らない
static int EX=-99; static bool noT1(int h){return EX==-3&&h==-2;}
static bool t1ok(int h){return (h<-1&&!noT1(h))||(h==-1&&g==0)||(h==0&&g>0);} // Type I の D_2 があってよい高さ
static bool dposs(const St&S,int i){return !S.bu[i]&&(Q[i]||t1ok(i-OF));} // まだ見えていない D_2 がありうる
static int needT; // 見つけるべき D_2 の印（ビット h+OF）
// 今の先頭か、それより左で必ず通る高さの最大: 開いた請求の証人と、まだ見えていない必要な d_h（b2 と同じ。proof.md §4「Pending heights」）。
// h+1 ≤ top なら、読んだ h からの下りは全部 f_{h+1} より後（h−1 の窓の外）
static int top; static void settop(const St&S){ top=-99; for(int i=0;i<S.nq;i++)top=max(top,(int)S.q[i].L); int un=needT&~S.found; if(un)top=max(top,31-__builtin_clz(un)-OF); }
static int LB(const St&S,int h){int i=h+OF; if(!Q[i-1])return S.c[i]; bool dfound=S.found>>i&1; int nd=(!dfound&&(S.bu[i]||(!Q[i]&&!t1ok(h)&&h<Y-1)))?1:0; // 補題 TII: c′ ≥ m_out + 3D_0 + (1−D_2)
  return max(0,max((top>=h+1?S.mm[i]:S.pr[i]+3*(S.U[i]-S.Up[i]))+nd,S.c[i]-2)); }
// 残った請求を満たすのに要る下りの数の下限の表。D[Z][maxh][L][u][G]: 今の先頭の高さ u から前に延ばして、高さ L の時刻までに
// Σ(u−L) をちょうど G 足すとき、Z に入る高さからの下りの数の最小。|G| > C は 0 とする（切らない側）
// 残り G は −C..C と、両端の外をまとめた目印（G<−C、G>C）で持つ。外の目印からは、一歩で届きうる所すべてに移れるとする（切らない側）。
const int C=60, W2=2*C+3; static unsigned char *DT; static int nH,nM;
static inline size_t ix(int Z,int mh,int L,int u){return ((((size_t)Z*nM+mh-LO)*nH+L-LO)*nH+u-LO)*W2;} // +G+C+1
static void table(){ nH=Y-LO; nM=Y+2-LO; size_t sz=(size_t)(1<<nH)*nM*nH*nH*W2; DT=(unsigned char*)malloc(sz); memset(DT,30,sz);
  for(int Z=0;Z<1<<nH;Z++)for(int mh=LO;mh<=Y+1;mh++)for(int L=LO;L<=Y-2;L++){ unsigned char*T[20]; for(int u=LO;u<Y;u++)T[u-LO]=DT+ix(Z,mh,L,u);
    // 高さ h へ1歩（δ = h−L を足す）: 残り g（添字 0..W2−1）から
    auto step=[&](int g,int h)->int{ int d=h-L; unsigned char*t=T[h-LO]; 
        if(g==W2-1){int m=t[W2-1]; for(int q=1;q<=d;q++)m=min(m,(int)t[W2-1-q]); return m;}
        if(g==0){int m=t[0]; for(int q=1;q<=-d;q++)m=min(m,(int)t[q]); return m;}
        int n=g-d; return t[n<0?0:n>W2-1?W2-1:n]; };
    bool ch=true; while(ch){ ch=false; for(int u=LO;u<Y;u++){ unsigned char*t=T[u-LO]; int suf[W2+1],prf[W2+1]; 
        if(u==LO){suf[W2]=30;for(int k=W2-1;k>=0;k--)suf[k]=min(suf[k+1],(int)T[0][k]);}
        if(u==Y-2){prf[0]=30;for(int k=0;k<W2;k++)prf[k+1]=min(prf[k],(int)T[Y-1-LO][k]);}
        for(int g=0;g<W2;g++){ int v=30; if(u==L&&g==C+1)v=0;
          if(u-1>=LO)v=min(v,step(g,u-1));
          if(u!=Y-1&&u+1<=mh)v=min(v,(Z>>(u+1-LO)&1)+step(g,u+1));
          if(u==LO&&LO<=mh){ int n=g+(L+1-LO)+(L-LO); n=g==0?0:min(n,W2-1); v=min(v,(Z&1)+suf[n]); } // 深い束: 残りは g+(L+1−LO)+(L−LO) 以上の何でも
          if(u==Y-2&&mh>=Y){ int n=g-(Y-1-L); n=g==W2-1?W2-1:max(n,0); v=min(v,(Z>>(Y-1-LO)&1)+prf[n+1]); } // 高い束: 残りは減るだけ
          if(v<t[g]){t[g]=v;ch=true;} } } } } }
// 今の道筋での Σ c′ の下限。x より下は (S) から 3 以上
static int cost0(const St&S){settop(S); int l=S.xl,t=0; for(int h=LO;h<0;h++)l+=LB(S,h); for(int h=0;h<Y;h++)t+=LB(S,h); if(g>0&&useS)l=max(l,3); return l+t;}
// M: d_x より後の下りの費用 + s_Q も Σ c′ の下限（proof.md (4.2)）
static int cost(const St&S){ int a=cost0(S); if(!SQ||REV)return a; int p=S.P; if(!(S.found>>OF&1)){p=0; for(int h=LO;h<Y;h++)p+=S.c[h+OF];} return max(a,p+SQ); }
// 請求を満たすまでに増える費用を入れた下限で切れるか
static bool pruned(const St&S,int co){ settop(S); int un=needT&~S.found; if(!S.nq&&!un)return false;
  for(int h=LO;h<Y;h++)if(un>>(h+OF)&1&&S.maxh<h)return true; // d_h は t より前にあるのに、もう高さ h に行けない
  int sl[20],Z0=0,Z1=0,all=(1<<nH)-1,low=S.xl; for(int h=LO;h<Y;h++){int i=h+OF,l=LB(S,h); if(h<0)low+=l; sl[h-LO]=l-S.c[i]+(Q[i-1]?2:0)+(dposs(S,i)&&h<=S.maxh?1:0); if(sl[h-LO]<=0)Z0|=1<<(h-LO); if(sl[h-LO]<=1)Z1|=1<<(h-LO);}
  int fl=(g>0&&useS)?max(0,3-low):0; int zs[20],nz=0; int need=K-co; int mhI=S.maxh;
  for(int v=0;v<=9;v++){int Z=0; for(int k=0;k<nH;k++)if(sl[k]<=v)Z|=1<<k; if(Z&&(!nz||Z!=zs[nz-1]))zs[nz++]=Z; if(Z==all)break;} // 余裕の小さい高さから順に足した組
  if(!nz||zs[nz-1]!=all)zs[nz++]=all;
  for(int z=0;z<nz;z++){ int Z=zs[z]; int sub=0; for(int k=0;k<nH;k++)if(Z>>k&1)sub+=max(0,sl[k]); if(Z&((1<<-LO)-1))sub+=fl;
    for(int i=0;i<S.nq;i++){ long lo,hi; const R&r=S.q[i]; lo=hi=r.V.c; bool sym=false; for(int k=0;k<S.nv;k++)if(r.V.v[k])sym=true; if(sym){rng(S,r.V,lo,hi);} // 足すべき G = −V
      int g0=(int)max(-(long)C-1,min((long)C+1,-hi))+C+1,g1=(int)max(-(long)C-1,min((long)C+1,-lo))+C+1; const unsigned char*t=DT+ix(Z,mhI,r.L,S.u); int m=30; for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]);
      if(m-sub>=need)return true; }
    // まだ見えていない d_h（h ∈ needT）の B の証人: 高さ h、今の先頭より前
    for(int h=LO;h<=Y-2;h++)if(un>>(h+OF)&1){ int i=h+OF, m=30;
      if(S.u<h+2&&(h+2<Y||S.hasY)){ // R で x+1 をまだ読んでいなければ、f_{x+1} は必ずもっと左
          // f_{h+2} が見えている一番左の到着のままの場合
        E V=add(S.A,S.rA[i+2],-1),n=add(S.N,S.rN[i+2],-1); V=add(V,n,-h); V.c+=1; long lo,hi; rng(S,V,lo,hi);
        int g0=(int)max(-(long)C-1,min((long)C+1,-hi))+C+1,g1=(int)max(-(long)C-1,min((long)C+1,-lo))+C+1; const unsigned char*t=DT+ix(Z,min(S.maxh,h+1),h,S.u); for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]); }
      if(S.maxh>=h+2){ // もっと左で h+2 に着く場合: そこまで上がり、そのあと h+1 から和 −1
        int a=0; for(int k=S.u+1;k<=min(h+2,Y-1);k++)a+=Z>>(k-LO)&1; m=min(m,a+(int)DT[ix(Z,h+1,h,h+1)+C]); }
      if(m-sub>=need)return true; } }
  return false; }
static void go(St&S);
// 時刻の束（高さの和 a、個数 n）を先頭に足す
static void pre(St&S,const E&a,const E&n){ S.A=add(S.A,a);S.N=add(S.N,n); for(int i=0;i<S.nq;i++){S.q[i].V=add(S.q[i].V,a);S.q[i].V=add(S.q[i].V,n,-S.q[i].L);} }
static E K0(int c){E e;memset(&e,0,sizeof e);e.c=c;return e;}
static void one(St&S,int h){ if(S.hn>=3990||S.nd6>=NV-1){fprintf(stderr,"履歴が長すぎる\n");exit(2);} pre(S,K0(h),K0(1)); S.u=h; hist[S.hn].u=h;hist[S.hn].A=S.A;hist[S.hn++].N=S.N; for(int k=LO;k<h&&k<Y;k++)S.pr[k+OF]=S.mm[k+OF],S.Up[k+OF]=S.U[k+OF]; if(h>LO)S.nd6=0; }
static bool dead(St&S){ for(int i=0;i<S.nq;i++){ if(S.q[i].L>S.maxh)return true; long lo,hi; rng(S,S.q[i].V,lo,hi);
      if(S.maxh<=S.q[i].L&&hi<0)return true; } return false; }
// 先頭の時刻で請求を確かめてから進む
static void check(St&S,int from){ 
  for(int i=from;i<S.nq;i++) if(S.q[i].L==S.u){ long lo,hi; rng(S,S.q[i].V,lo,hi); if(lo>0||hi<0)continue; 
      if(lo==0&&hi==0){ if(S.q[i].B)S.fB=-1; S.q[i]=S.q[--S.nq]; i--; continue; }
      { St T=S; if(T.ne<NEQ){ T.eq[T.ne++]=T.q[i].V; if(T.q[i].B)T.fB=-1; T.q[i]=T.q[--T.nq]; if(prop(T))check(T,i);} else {T.q[i]=T.q[--T.nq]; capn++; check(T,i);} }
  }
  go(S); }
static void addreq(St&S,int rh,int L,bool B){ // ret[rh] の上りの請求、証人の高さ L
  R r; r.L=L;r.B=B; r.V=add(S.A,S.rA[rh+OF],-1); E n=add(S.N,S.rN[rh+OF],-1); r.V=add(r.V,n,-L); r.V.c+=1; r.id=0; if(S.nq>=24){fprintf(stderr,"請求が多すぎる\n");exit(2);} S.q[S.nq++]=r; }
static char trs[20000]; static bool tr=false; // 道筋の文字（深さ優先なので共有）
static void put(St&S,const char*p){if(!tr)return; int l=strlen(p); memcpy(trs+S.ns,p,l+1);S.ns+=l;}
static int newvar(St&S,int lb,int ub){ if(S.nv>=NV){fprintf(stderr,"変数が足りない\n");exit(2);} S.lb[S.nv]=lb;S.ub[S.nv]=ub; return S.nv++; }
static bool addeq(St&S,const E&V){ long lo,hi; rng(S,V,lo,hi); if(lo>0||hi<0)return false; if(lo==0&&hi==0)return true; if(S.ne>=NEQ){capn++;return true;} S.eq[S.ne++]=V; return prop(S); }
// 高い束を先頭まで足したあとの始末
static bool blkend(St&S){ S.hasY=true;
  if(S.pk>=0){ E a=K0(Y-1),n=K0(1); a.v[S.pk]=2*Y-1; n.v[S.pk]=2; S.rA[Y+1+OF]=add(S.A,a,-1); S.rN[Y+1+OF]=add(S.N,n,-1); S.top=true; S.pk=-1;
    if(S.m0){ // 高さ x+1 の時刻 s < d_y は全部 Σ_{[s,d_y)} (u−x−1) ≤ −1（proof.md (3.2)）。s = この束で x+2 に上る時刻
      E V=add(S.rA[Y+1+OF],S.rN[Y+1+OF],-Y); V.c+=1; int z=newvar(S,0,INF); V.v[z]=1; if(!addeq(S,V))return false; } } // x+2 への最初の上りの時刻から後ろ
  if(S.pd>=0){ R r; r.L=Y-2; r.B=false; r.id=0; r.V=K0(1); r.V.v[S.pd]=3; if(S.nq>=24){fprintf(stderr,"請求が多すぎる\n");exit(2);} S.q[S.nq++]=r; S.found|=1<<(Y+OF); S.pd=-1; }
  return true; } // d_y の A の払い: 束の中の部分は 3·pd
// d_x の B の払い（窓は f_{x+2}−1 まで、σ から d_x までは up-dip だけ）: V_0 = Σ_{[d_x, f_{x+2}−1)} (u−x) + 1、V_0 + (σ から d_x までの up-dip の数) = 0
static E V0y(const St&S){ E V=add(S.A,S.N,-(Y-1)); V.c+=1; return V; } // [今の先頭, d_y+2) の分（d_y+1 は x なので 0）
static E V0x(const St&S){ E V=add(S.A,S.rA[Y+1+OF],-1); E n=add(S.N,S.rN[Y+1+OF],-1); V=add(V,n,-(Y-1)); V.c+=1; return V; }
// d_x を読んだとき x+2 をまだ読んでいなければ、f_{x+2} は d_y より後。d_y+2 から f_{x+2}−1 までの分を、下りの数 (nx, m) で場合分けする（proof.md (3.3)）。
// V = Σ_{[σ, d_y+2)} (u−x) + 1。後ろの部分の x+1 の時刻の数 p、x より下の面積 A で V + p − A = 0
template<class F> static void later(const St&S,E V,F f){
#ifdef GUIDE
  { St T=S; int nx=0,m=0; for(int i=gy+1;i<gn&&gu[i]<Y+1;i++)if(gw[i]=='-'){ if(gu[i]==Y-1)nx++; else if(gu[i]<Y-1&&gu[i]>=LO)m++; }
    int lo=nx,hi=nx+1,ml=m,mh=m+1; if(m>5){ml=5;mh=6;} for(nx=lo;nx<hi;nx++)for(m=ml;m<mh;m++){
#else
  for(int nx=0;nx<K;nx++)for(int m=0;m<=(nx?5:0);m++){
#endif
    St W=S; int i=Y-1+OF; W.c[i]+=nx;W.mm[i]+=nx;W.pr[i]+=nx;W.xl+=m; W.P+=nx+m; if(cost(W)>=K)continue;
    if(m<5){ E e=V; int p=newvar(W,nx?1:0,INF); e.v[p]+=1; if(nx){ int z=newvar(W,0,INF); e.v[z]=1; e.c-=nx+(m+1)*(m+1)-1; } if(!addeq(W,e))continue; }
    if(tr){char b[24]; sprintf(b,"{%d,%d}",nx,m); put(W,b);} f(W); }
#ifdef GUIDE
  }
#endif
}
// 高さ h の下りの A 払い: 帰りの上り ret[h] の証人は、下りと帰りの間（履歴）か、下りより前（請求）
// blk: 高い束の残り（s2, n2）をそのあとに足す
static void fin(St&S,const E*s2,const E*n2){ if(!s2){check(S,0);return;} pre(S,*s2,*n2); int i=Y-1+OF; S.pr[i]=S.mm[i]; S.Up[i]=S.U[i]; S.rA[Y+OF]=S.A;S.rN[Y+OF]=S.N; if(blkend(S)&&cost(S)<K)go(S); }
static void reqA(St&S,int h,const E*s2=0,const E*n2=0){ int L=h-2; if(L<LO){fin(S,s2,n2);return;} int i=h+OF;
  for(int k=S.rh[i];k<S.hn;k++)if(hist[k].u==L){ E V=add(hist[k].A,S.rA[i],-1); E n=add(hist[k].N,S.rN[i],-1); V=add(V,n,-L); V.c+=1; long lo,hi; rng(S,V,lo,hi);
      if(lo>0||hi<0)continue; if(lo==0&&hi==0){fin(S,s2,n2);return;}
      St T=S; if(T.ne<NEQ){T.eq[T.ne++]=V; if(prop(T))fin(T,s2,n2);} else {capn++;fin(T,s2,n2);} }
  addreq(S,h,L,false); fin(S,s2,n2); }
// 高さ h の下り（時刻はもう足してある、先頭がその下り）に払いの印を付ける。type2: 次も下り
static void status(St&S,int h,int type2){ int i=h+OF; bool inQ=Q[i];
#ifdef GUIDE
  const char gg=gk[S.t];
#define OKG(c) (gg==c)
#else
#define OKG(c) 1
#endif
  if(OKG('u')){ St T=S; T.c[i]+=4;T.mm[i]+=4;T.U[i]++; put(T,"u"); if(cost(T)<K)check(T,0); }
  if(OKG('a')){ St T=S; T.c[i]+=1;T.mm[i]+=1; put(T,"a"); if(cost(T)<K)reqA(T,h); }
  if(S.bu[i])return;
  if(h==Y-2&&!S.hasY&&!ONE)return; // X では、払う上り f_{x+1}−1 が d_x より後のことがある（請求なしで許す）。 R: x−1 の B の払いは f_{x+1} ≤ d_y より前
  bool isx=(h==0&&g>0), t1o=t1ok(h);
  // B だけ
  if(OKG('b')&&!inQ&&!isx&&h!=EX){ St T=S; T.c[i]+=1;T.mm[i]+=1;T.bu[i]=1; put(T,"b"); if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2<=Y&&(h+2<Y||S.hasY)){addreq(T,h+2,h,true);T.fB=h;} check(T,0);} }
  // D_2
  if(type2?!inQ:!(isx||(t1o&&!inQ)))return;
  if(OKG('d')){ St T=S; T.mm[i]+=1; T.bu[i]=1; if(isx)for(int k=LO;k<Y;k++)T.P+=T.c[k+OF]; T.found|=1<<i; put(T,"d"); if(isx&&S.top&&!addeq(T,V0x(T)))return; if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2<=Y&&(h+2<Y||S.hasY)){addreq(T,h+2,h,true);T.fB=h;} if(isx&&!S.top)later(T,V0y(T),[&](St&W){reqA(W,h);}); else reqA(T,h);} }
}
// 補題 S の検査（q = x−6 ∈ T_2）: true なら、この状態を通る語は Σ c′ < K にならない。proof.md §4
// nd6, dj: 一番左の x−4 の時刻 F より前にある深い束（変数 j の番号、j=0 の束は −1）
static bool lemS(const St&S,int co){ settop(S); int i=LO+OF; if(!Q[i-1])return false; int un=(S.mm[i]-3*S.U[i])-(S.pr[i]-3*S.Up[i]); /* F より前の下りの本数 */ if(un<=0)return false;
  int l=0,t=0; for(int h=LO+1;h<0;h++)l+=LB(S,h); for(int h=0;h<Y;h++)t+=LB(S,h); int rem=K-1-t-l; // c′(LO) はこれ以下でなければならない
  int p=S.pr[i]+3*(S.U[i]-S.Up[i]); if(rem<p)return true; if(rem>p||S.c[i]<=rem||S.mm[i]<=rem)return false;
  // rem = p: F = f_{x−4}、A_− = 4、窓の外の下りは F より後のものだけ、D_0 も見えたものだけ、D_2(LO) = 1
  if(un>3)return true; int dv=-1; for(int k=0;k<S.nd6;k++)if(S.dj[k]>=0){if(dv>=0)return true; dv=S.dj[k];}
  if(dv<0)return false; St T=S; for(int k=dv;k<dv+2;k++){ int w=k==dv?2:1; /* (j,b)=(2,4) */ if(T.lb[k]>w||T.ub[k]<w)return true; T.lb[k]=T.ub[k]=w; } return !prop(T); }
// 補題 W の検査（c/proof.md §4 の Test W、みつご-アユム）。x−6 ∈ T_2、c′(LO) ≤ rem = p + r。F より前の下り（nd6 本、それぞれ後ろに深い束）を、窓の外（1）、
// 中（面積 b）、中で d_{x−6} の谷を含む（j≥2, b≥4、b−4、高々1つ）に割り当て、外の数 + max(中の和, 中の本数 − 3) ≤ r となる割り当てが式と合わなければ切る（true）
static bool tW(const St&T,const int*D,int n,int k,int out,int in,int sum,bool val,int r){
  if(out+max(sum,in-3)>r)return false; if(k==n)return true;
  if(tW(T,D,n,k+1,out+1,in,sum,val,r))return true;
  if(D[k]<0)return tW(T,D,n,k+1,out,in+1,sum,val,r);
  for(int v=0;v<(val?1:2);v++)for(int w=v?0:1;w<=r;w++){ int b=w+4*v; for(int j=v?2:1;j<=b;j++){ if((b-j)%2||b>j*j||(v&&b<j+2))continue; /* 谷は深さ2の時刻を含むので b ≥ j+2 */ St U=T; int x=D[k],B=(b-j)/2; if(U.lb[x]>j||U.ub[x]<j||U.lb[x+1]>B||U.ub[x+1]<B)continue;
    U.lb[x]=U.ub[x]=j;U.lb[x+1]=U.ub[x+1]=B; if(!prop(U))continue; if(tW(U,D,n,k+1,out,in+1,sum+w,val||v,r))return true; } }
  return false; }
static bool testW(const St&S){ settop(S); int i=LO+OF; if(!Q[i-1])return false; int un=(S.mm[i]-3*S.U[i])-(S.pr[i]-3*S.Up[i]); if(un!=S.nd6||un<=0)return false;
  int t=0; for(int h=LO+1;h<Y;h++)t+=LB(S,h); int r=K-1-t-(S.pr[i]+3*(S.U[i]-S.Up[i])); if(r<0)return true; if(r>4||un>8)return false; return !tW(S,S.dj,un,0,0,0,0,false,r); }
static long long sk=0;
#ifdef GUIDE
static long gst=0; static int gmin; // 通った状態の数、一番左まで行けた時刻
#endif
static void go(St&S){ nodes++; int co=cost(S); if(co>=K||dead(S))return;
#ifdef GUIDE
  // なぞる検査では葉で止まらず、語の最初まで進む。どの状態でも切られてはいけない
  if(lemS(S,co)||testW(S)||pruned(S,cost0(S)))return; gst++; gmin=min(gmin,S.t); if(S.t==0&&S.nq==0&&(S.found&needT)==needT)leaves++;
#else
  if(S.nq==0&&(S.found&needT)==needT){ if(lemS(S,co)||testW(S)){sk++;return;} leaves++; if(leaves<=maxprint){printf("生き残り cost=%d %s |",cost(S),trs); for(int i=0;i<S.nv;i++)printf(" z%d∈[%d,%d]",i,S.lb[i],S.ub[i]>=INF?-1:S.ub[i]); for(int e=0;e<S.ne;e++){printf(" | %d",S.eq[e].c);for(int i=0;i<S.nv;i++)if(S.eq[e].v[i])printf("%+dz%d",S.eq[e].v[i],i);printf("=0");} printf("\n");} if(ONE){ printf("X K=%d Q=%s 生き残りあり（節点 %lld で打ち切り）\n",K,QS,nodes); exit(1); } return; }
  if(pruned(S,cost0(S)))return;
#endif
  int u=S.u; char b[24];
  bool okUp=true,okDn=true;
  if(S.fB>-99&&S.fB!=-1000&&S.fB!=-1){} 
  // B の窓: 高さ h では前は h+1 だけ、h+1 では前は h だけ
  int fh=-100; for(int i=0;i<S.nq;i++)if(S.q[i].B)fh=S.q[i].L;
  // 複数の B の請求が同時に残ることもある: 全部の条件を満たす
  for(int i=0;i<S.nq;i++)if(S.q[i].B){int h=S.q[i].L; if(u==h)okUp=false; else if(u==h+1)okDn=false; }
  if(u==Y-1)okDn=false; // 高い束の先頭
#ifdef GUIDE
  if(S.t==0)return; if(gw[S.t-1]=='+')okDn=false; else okUp=false;
#endif
  if(okUp){ if(u-1>=LO){ St T=S; T.t--; one(T,u-1); T.rA[u+OF]=T.A;T.rN[u+OF]=T.N;T.rh[u+OF]=T.hn; T.nd=1; if(tr)sprintf(b," %d",u-1);if(tr)put(T,b); check(T,0);}
    else { // 深い束: x−6 以下。2j+1 個、面積 b
      for(int z=0;z<2;z++){ St T=S; E a=K0(LO-1),n=K0(1); int j0=1,j1=INF,B0=0,B1=INF;
#ifdef GUIDE
        int q=S.t-1,ar=0; while(q>=0&&gu[q]<LO){ar+=LO-1-gu[q];q--;} if(q<0){ if(S.nq==0&&(S.found&needT)==needT)leaves++; return; } int J=(S.t-1-q-1)/2; if((J>0)!=(z==1))continue; j0=j1=J;B0=B1=ar-J; T.t=q;
#endif
        if(z){int j=newvar(T,j0,j1),B=newvar(T,B0/2,B1>=INF?INF:B1/2); /* b=j+2B: b ≡ j (mod 2)、0 ≤ B ≤ j(j−1)/2 */ n.v[j]=2; a.v[j]=2*(LO-1)-1; a.v[B]=-2; T.dj[T.nd6]=j; } else T.dj[T.nd6]=-1; T.nd6++;
        pre(T,a,n); one(T,LO); if(tr)sprintf(b,z?" [~] %d":" . %d",LO); if(tr)put(T,b); T.nd=-1; status(T,LO,z);} } }
  if(okDn&&u+1<=S.maxh){ int h=u+1,t2=S.nd<0; if(h<Y-1){ St T=S; T.t--; one(T,h); T.nd=-1; if(tr)sprintf(b," %d",h);if(tr)put(T,b); status(T,h,t2);} 
    else { // 高い束: Y−1 から Y−1 まで
      int a0=1,a1=INF,b0=0,b1=S.maxh>=Y+1?INF:0;
#ifdef GUIDE
      int q=S.t-1,na=-1,nb=0; while(q>=0&&gu[q]>=Y-1){na+=gu[q]==Y-1;nb+=gu[q]==Y+1;if(gu[q]>Y+1)return;q--;} if(q<0){ if(S.nq==0&&(S.found&needT)==needT)leaves++; } if(na<0||(q<0&&na<1&&nb))return; a0=a1=na; /* q<0 は語が束の中から始まる場合。束の先に請求は残らない */ if(b1>=nb)b0=b1=nb; else return;
      if(na==0)
#endif
      { St T=S; T.t--; one(T,h); T.nd=-1; if(tr)sprintf(b," %d",h);if(tr)put(T,b); status(T,h,t2); }
#ifdef GUIDE
      if(na>0)
#endif
      if(S.maxh>=Y)for(int o=0;o<3;o++){ // o=0: x+2 に届かない束、1: 届く束、2: 届かず d_y を含む束（R）
        if(o==1&&(REV||S.maxh<Y+1))continue; if(o==2&&(!REV||ONE||(S.found>>(Y+OF)&1)))continue;
#ifdef GUIDE
        if((o==1)!=(nb>0))continue; int kd=0,kk=0; if(o==1){int z=q+1; while(gu[z]!=Y+1)z++; kk=(z-q-3)/2;} for(int z=q+1;z<S.t;z++)if(gu[z]==Y&&gk[z]=='d'&&gw[z]=='-'&&gw[z+1]=='+')kd=(z-q)/2; if(REV&&!ONE&&(o==2)!=(kd>0))continue;
#endif
        St T=S; E a=K0(0),bf=K0(0); int va=-1;
#ifdef GUIDE
        T.t=q+1; const char gg=gk[S.t-1];
        if(o==0){va=newvar(T,na,na);a.v[va]=1;} else if(o==1){T.pk=newvar(T,kk,kk);int z=newvar(T,na-1-kk,na-1-kk),y=newvar(T,nb-1,nb-1);a.c=1;a.v[T.pk]=a.v[z]=1;bf.c=1;bf.v[y]=1;} else {T.pd=newvar(T,kd,kd);int z=newvar(T,na-kd,na-kd);a.v[T.pd]=a.v[z]=1; if(na<=kd)continue;}
#else
        if(o==0){va=newvar(T,1,INF);a.v[va]=1;} else if(o==1){T.pk=newvar(T,0,INF);int z=newvar(T,0,INF),y=newvar(T,0,INF);a.c=1;a.v[T.pk]=a.v[z]=1;bf.c=1;bf.v[y]=1;} else {T.pd=newvar(T,1,INF);int z=newvar(T,1,INF);a.v[T.pd]=a.v[z]=1;}
#endif
        E s1=K0(Y-1),n1=K0(1),s2=add(add(K0(0),a,2*Y-1),bf,2*Y+1),n2=add(add(K0(0),a,2),bf,2);
        // 先に請求（下りの払い）を付けるので、最後の時刻→残りの順に足す
        pre(T,s1,n1); T.u=h; for(int k=LO;k<Y;k++)if(k<h)T.pr[k+OF]=T.mm[k+OF],T.Up[k+OF]=T.U[k+OF]; T.nd6=0; if(tr)sprintf(b," ^%c%d",".TD"[o],h);if(tr)put(T,b);
        int i=h+OF;
        for(int k=0;k<4;k++){ if(k==2||!OKG("uabd"[k]))continue; St W=T; char m[2]={"uabd"[k],0}; // x の B の払いは d_x だけが受ける
          if(k==3){ if(W.bu[i]||o||t2)continue; /* d_x は Type I */ W.bu[i]=1; W.maxh=min(W.maxh,h+1); for(int q=LO;q<Y;q++)W.P+=W.c[q+OF]; W.found|=1<<i;
            W.mm[i]++; put(W,m); int j=newvar(W,0,INF),j2=newvar(W,0,INF); E e=K0(0); e.v[va]=1;e.v[j]=e.v[j2]=-1; E V=W.top?V0x(W):V0y(W); V.v[j]+=1; if(cost(W)>=K||!addeq(W,e))continue; // j: σ から d_x までの up-dip の数
            if(W.top){ if(addeq(W,V))reqA(W,h,&s2,&n2); } else later(W,V,[&](St&X){reqA(X,h,&s2,&n2);}); continue; }
          W.c[i]+=k==0?4:1; W.mm[i]+=k==0?4:1; W.U[i]+=k==0; put(W,m); if(cost(W)>=K)continue;
          if(k==1)reqA(W,h,&s2,&n2); else fin(W,&s2,&n2); }
      } } }
}

static bool dy0; // なぞる検査: d_y の直前が x か
static void run(int a0,int a1,int b0,int b1,int k0,int t){ // a0..b1: 最初の束の up-dip の数と x+2 の数の範囲、k0: なぞる検査での pk か pd（−1 なら自由）
  needT=1<<OF; if(EX>-99)needT|=1<<(EX+OF); if(REV&&!ONE)needT|=1<<(Y+OF); for(int h=LO;h<Y;h++)if(Q[h+OF]&&!(ONE&&h==Y-2)) /* X では d_{x−1} は d_x より後でもよい */needT|=1<<(h+OF);
  static St S0; memset(&S0,0,sizeof S0); S0.maxh=REV?Y:Y+1; S0.fB=-1; S0.t=t; S0.pk=S0.pd=-1; S0.u=Y-1; S0.nd=1; put(S0,REV?"x":"y");
  int k1=k0<0?INF:k0; if(k0<0)k0=0;
  for(int o=0;o<4;o++){ St S=S0; R r; r.V=K0(1); r.B=false; r.id=0; E a=K0(0),bf=K0(0);
    if(!REV){ // 時刻 d_y+1（高さ x）の上りの請求、証人は x−1。束のあとに d_y が来るので x+2 に届く束は a ≥ pk
      // o=0: 最後の束は x+2 に届かない（d_y の直前は x）。1: 届いて、そのあと d_y まで x+1, x+2 だけ。2: 届いて、そのあと x に戻り、d_y の直前は x。3: 同じで d_y の直前は x+2
      if(o>3)break; r.L=Y-2; S.q[S.nq++]=r; pre(S,K0(Y),K0(1)); bool G=k1<INF; S.m0=o==0||o==2;
      if(o==0){ if(b0>0)continue; int v=newvar(S,a0,a1); a.v[v]=1; }
      else { if(b1<1)continue; int z0=o==1?0:1,z1=o==1?0:INF,y0=o==3?1:0,y1=INF; if(G){ z0=z1=a0-k0; y0=y1=b0-1; if((o==1)!=(z0==0))continue; if(o>1&&(o==2)!=dy0)continue; }
        S.pk=newvar(S,k0,k1); int z=newvar(S,z0,z1),y=newvar(S,y0,y1); a.v[S.pk]=a.v[z]=1; bf.c=1; bf.v[y]=1; }
      E s=add(add(K0(Y-1),a,2*Y-1),bf,2*Y+1),n=add(add(K0(1),a,2),bf,2); pre(S,s,n); S.rA[Y+OF]=S.A;S.rN[Y+OF]=S.N; if(tr)put(S,o==0?"^.":o==1?"^T":o==2?"^U":"^V"); if(blkend(S))go(S);
    } else { // 時刻 d_x+1（高さ x−1）の上りの請求、証人は x−2
      if(o==3||(ONE&&o==2))break; r.L=Y-3; S.q[S.nq++]=r; pre(S,K0(Y-1),K0(1)); int i=Y-1+OF; S.mm[i]=1;S.bu[i]=1;S.found|=1<<i;
      if(o==0){ if(a0>0)continue; if(tr)put(S,"."); go(S); continue; } if(a1<1)continue;
      if(o==1){ if(k1<INF&&k0&&!ONE)continue; int v=newvar(S,max(a0,1),a1); a.v[v]=1; } else { if(k1<INF&&(!k0||a0<=k0))continue; S.pd=newvar(S,max(k0,1),k1); int z=newvar(S,k1<INF?a0-k0:1,k1<INF?a0-k0:INF); a.v[S.pd]=a.v[z]=1; }
      E s=add(K0(0),a,2*Y-1),n=add(K0(0),a,2); if(tr)put(S,o==1?"^.":"^D"); fin(S,&s,&n); } } }
#ifdef GUIDE
// 標準入力の各行 "x 語 払いの列" をなぞる（b2/back/guide.py と同じ形から g を除いたもの）。順序 M・R は語から決める
int main(){ if(getenv("EX"))EX=atoi(getenv("EX")); static char w[9000],k[9000]; int x; long n[2]={0,0},bad=0,nsq=0; g=Y=1; maxprint=0;useS=getenv("USES")!=0; table();
  while(scanf("%d %8999s %8999s",&x,w,k)==3){ gn=strlen(w); gu[0]=-x; for(int i=0;i<gn;i++){gw[i]=w[i];gk[i]=k[i];gu[i+1]=gu[i]+(w[i]=='+'?1:-1);}
    int sum[40]={0}; memset(Q,0,sizeof Q); int dy=-1,dx=-1;
    for(int i=0;i<gn;i++)if(w[i]=='-'){int h=gu[i]; bool I=k[i]=='d'&&w[i+1]=='+'; if(h==Y&&I)dy=i; if(h==0&&I)dx=i; if(k[i]=='d'&&w[i+1]=='-'&&h>=LO-1&&h<Y)Q[h+OF]=1; if(h>=LO&&h<Y)sum[h+OF]+=k[i]=='u'?4:k[i]=='d'?0:1;}
    int tot=0; for(int h=LO;h<Y;h++)tot+=sum[h+OF]-2*Q[h+OF-1]; if(dy<0||dx<0){printf("送り手が無い\n");bad++;continue;}
    ONE=getenv("ONE")!=0; REV=ONE||dy<dx; int st=REV?dx:dy,q=st-1,na=REV?0:-1,nb=0; while(q>=0&&gu[q]>=Y-1){na+=gu[q]==Y-1;nb+=gu[q]==Y+1;q--;}
    int pre=0; for(int i=0;i<=dx;i++)if(w[i]=='-'&&gu[i]>=LO&&gu[i]<Y)pre+=k[i]=='u'?4:k[i]=='d'?0:1; for(int h=LO;h<Y;h++)pre-=2*Q[h+OF-1]; // d_x までの本当の和
    SQ=!REV&&!Q[Y-2+OF]&&getenv("PRE")?pre:0; nsq+=SQ!=0; if(ONE&&!useS&&!Q[Y-2+OF])tot=pre; // X: x−1 ∉ Q なら d_x までの和、x−1 ∈ Q なら全体の和の下限
    int k0=0; if(!REV&&nb){int z=q+1; while(gu[z]!=Y+1)z++; k0=(z-q-3)/2;} if(REV&&!ONE&&dy>q)k0=(dy-q)/2;
    dy0=gu[dy-1]==0; gy=dy; leaves=0; K=tot+1; run(na,na,nb,nb,k0,q+1); n[REV]++; if(!leaves){bad++; if(bad<5)printf("切られた %c x=%d 和=%d %s\n",REV?'R':'M',x,tot,w);} }
  printf("なぞった組 M %ld R %ld 切られた %ld 状態 %ld s つき %ld\n",n[0],n[1],bad,gst,nsq); return bad>0; }
#else
int main(int ac,char**av){ if(getenv("EX"))EX=atoi(getenv("EX")); if(EX>-99&&(EX<-3||EX>-2)){puts("EX は -2 か -3");return 2;} g=Y=1; QS=av[3]; ONE=av[1][0]=='X'; REV=ONE||av[1][0]=='R'; K=atoi(av[2]); if(strcmp(av[3],"-")){char b[99];strcpy(b,av[3]);for(char*p=strtok(b,",");p;p=strtok(0,","))Q[atoi(p)+OF]=1;} if(EX>-99&&Q[EX+OF]){puts("EX は Q に入らない");return 2;}
  if(ac>4&&atoi(av[4]))useS=0; if(ac>6)SQ=atoi(av[6]); if(SQ&&(REV||Q[Y-2+OF])){fprintf(stderr,"s_Q は M で x−1 ∉ Q のときだけ\n");return 2;} if(ac>5){maxprint=atoi(av[5]);tr=maxprint>0;}
  table(); run(0,INF,0,INF,-1,0);
  printf("%s K=%d Q=%s s=%d (S)=%d 節点 %lld 生き残り %lld 補題Sで消えた %lld 式あふれ %lld LP %lld うち解なし %lld 桁あふれ %lld\n",av[1],K,av[3],SQ,useS,nodes,leaves,sk,capn,lpn,lpcut,lpof); return leaves?1:0; }
#endif
