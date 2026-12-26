// 後ろ向き探索による局所不等式の証明器。設計は back/README.md。
// 使い方: ./back g K Q [nolowS] [maxprint]   y = x+g、Σ_{x−5}^{y−1} c′ ≥ K を示す（生き残り 0 なら証明）。Q は "-6,1" の形、"-" は空。
// 高さは x からの差で表す。x+1..y−1 と x−1（g≥2 のとき）は T_1 に入らない。
#include <cstdio>
#include <cstddef>
#include <cstdlib>
#include <cstring>
#include <algorithm>
using namespace std;
const int NV=32, INF=1<<28, LO=-5, OF=8;
int g,Y,K,useS=1,maxprint=20; bool Q[20]; // Q[h+OF]
// 語をなぞる検査（-DGUIDE）: 本物の語の動きと払いだけを許して、枝が切られないかを見る
#ifdef GUIDE
static int gu[9000],gn; static char gw[9000],gk[9000]; // 高さ（x からの差）、文字、下りの払い u/a/b/d
#endif
long long nodes=0,leaves=0,capn=0;
struct E{int c; short v[NV]; };
static inline E add(E a,const E&b,int k=1){a.c+=k*b.c;for(int i=0;i<NV;i++)a.v[i]+=k*b.v[i];return a;}
struct R{E V;int L;bool B;int id;}; // V = Σ_{[t,r)}(u−L)+1、今の先頭 t まで
struct St{ int u,nd; int nv; int lb[NV],ub[NV]; E eq[12]; int ne;
  E A,N; E rA[20],rN[20]; bool rv[20]; R q[24]; int nq; int maxh; int c[20],mm[20],pr[20],U[20],Up[20]; bool bu[20]; int found; int fB; int tseen;
  int ns; int t; int hn, rh[20]; int nd6, dj[NV]; };
static struct H{int u;E A,N;} hist[4000]; // 見えている時刻の履歴（深さ優先なので共有の積み重ねでよい）。rh[h] は上り ret[h] を入れたときの長さ
static bool prop0(St&S){ // 区間の伝播
  for(int it=0;it<20;it++){bool ch=false; for(int e=0;e<S.ne;e++){const E&q=S.eq[e]; long lo=q.c,hi=q.c;int il=0,ih=0; 
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i]; if(a<-1e14)il++; else lo+=a; if(b>1e14)ih++; else hi+=b;}
      if((!il&&lo>0)||(!ih&&hi<0))return false;
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i];
        bool af=a>-1e14,bf=b<1e14; // k z = −(残り)
        if(il-(af?0:1)==0){ long rl=lo-(af?a:0); long m=-rl; // k z ≤ m
          if(k>0){long z=m>=0?m/k:-((-m+k-1)/k); if(z<S.ub[i]){S.ub[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?((-m)+kk-1)/kk:-(m/kk); if(z>S.lb[i]){S.lb[i]=z;ch=true;}} }
        if(ih-(bf?0:1)==0){ long rh=hi-(bf?b:0); long m=-rh; // k z ≥ m
          if(k>0){long z=m>=0?(m+k-1)/k:-((-m)/k); if(z>S.lb[i]){S.lb[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?(-m)/kk:-((m+kk-1)/kk); if(z<S.ub[i]){S.ub[i]=z;ch=true;}} }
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
static bool L1=false; // true: x−1 ∈ T_1 と仮定する（g≥2）
static bool must(int h){return (h==0&&g>0)||(h==-1&&L1);} // T_1 と仮定した高さ。B の払いは必ず d_h
static bool t1ok(int h){return h<-1||(h==-1&&g==0)||must(h);} // Type I の D_2 があってよい高さ
static bool dposs(const St&S,int i){return !S.bu[i]&&(Q[i]||t1ok(i-OF));} // まだ見えていない D_2 がありうる
static int needT; // 見つけるべき D_2 の印（ビット h+OF）
// 今の先頭か、それより左で必ず通る高さの最大: 開いた請求の証人と、まだ見えていない d_h。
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
static int cost(const St&S){settop(S); int l=0,t=0; for(int h=LO;h<0;h++)l+=LB(S,h); for(int h=0;h<Y;h++)t+=LB(S,h); if(g>0&&useS)l=max(l,3); return l+t;}
// 請求を満たすまでに増える費用を入れた下限で切れるか
static bool pruned(const St&S,int co){ settop(S); int un=needT&~S.found; if(!S.nq&&!un)return false;
  for(int h=LO;h<Y;h++)if(un>>(h+OF)&1&&S.maxh<h)return true; // d_h は t より前にあるのに、もう高さ h に行けない
  int sl[20],Z0=0,Z1=0,all=(1<<nH)-1,low=0; for(int h=LO;h<Y;h++){int i=h+OF,l=LB(S,h); if(h<0)low+=l; sl[h-LO]=l-S.c[i]+(Q[i-1]?2:0)+(dposs(S,i)&&h<=S.maxh?1:0); if(sl[h-LO]<=0)Z0|=1<<(h-LO); if(sl[h-LO]<=1)Z1|=1<<(h-LO);}
  int fl=(g>0&&useS)?max(0,3-low):0; int zs[20],nz=0; int need=K-co; int mhI=S.maxh;
  for(int v=0;v<=9;v++){int Z=0; for(int k=0;k<nH;k++)if(sl[k]<=v)Z|=1<<k; if(Z&&(!nz||Z!=zs[nz-1]))zs[nz++]=Z; if(Z==all)break;} // 余裕の小さい高さから順に足した組
  if(!nz||zs[nz-1]!=all)zs[nz++]=all;
  for(int z=0;z<nz;z++){ int Z=zs[z]; int sub=0; for(int k=0;k<nH;k++)if(Z>>k&1)sub+=max(0,sl[k]); if(Z&((1<<-LO)-1))sub+=fl;
    for(int i=0;i<S.nq;i++){ long lo,hi; const R&r=S.q[i]; lo=hi=r.V.c; bool sym=false; for(int k=0;k<S.nv;k++)if(r.V.v[k])sym=true; if(sym){rng(S,r.V,lo,hi);} // 足すべき G = −V
      int g0=(int)max(-(long)C-1,min((long)C+1,-hi))+C+1,g1=(int)max(-(long)C-1,min((long)C+1,-lo))+C+1; const unsigned char*t=DT+ix(Z,mhI,r.L,S.u); int m=30; for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]);
      if(m-sub>=need)return true; }
    // まだ見えていない d_h（h ∈ needT）の B の証人: 高さ h、今の先頭より前
    for(int h=LO;h<=Y-2;h++)if(un>>(h+OF)&1){ int i=h+OF, m=30;
      if(S.u<h+2){ // f_{h+2} が見えている一番左の到着のままの場合
        E V=add(S.A,S.rA[i+2],-1),n=add(S.N,S.rN[i+2],-1); V=add(V,n,-h); V.c+=1; long lo,hi; rng(S,V,lo,hi);
        int g0=(int)max(-(long)C-1,min((long)C+1,-hi))+C+1,g1=(int)max(-(long)C-1,min((long)C+1,-lo))+C+1; const unsigned char*t=DT+ix(Z,min(S.maxh,h+1),h,S.u); for(int k=g0;k<=g1;k++)m=min(m,(int)t[k]); }
      if(S.maxh>=h+2){ // もっと左で h+2 に着く場合: そこまで上がり、そのあと h+1 から和 −1
        int a=0; for(int k=S.u+1;k<=min(h+2,Y-1);k++)a+=Z>>(k-LO)&1; m=min(m,a+(int)DT[ix(Z,h+1,h,h+1)+C]); }
      if(m-sub>=need)return true; } }
  return false; }
static char trs[20000]; static bool tr=false; // 道筋の文字（深さ優先なので共有）
static void put(St&S,const char*p){if(!tr)return; int l=strlen(p); memcpy(trs+S.ns,p,l+1);S.ns+=l;}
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
      { St T=S; if(T.ne<12){ T.eq[T.ne++]=T.q[i].V; if(T.q[i].B)T.fB=-1; T.q[i]=T.q[--T.nq]; if(prop(T))check(T,i);} else {T.q[i]=T.q[--T.nq]; capn++; check(T,i);} }
  }
  go(S); }
static void addreq(St&S,int rh,int L,bool B){ // ret[rh] の上りの請求、証人の高さ L
  R r; r.L=L;r.B=B; r.V=add(S.A,S.rA[rh+OF],-1); E n=add(S.N,S.rN[rh+OF],-1); r.V=add(r.V,n,-L); r.V.c+=1; r.id=0; if(S.nq>=24){fprintf(stderr,"請求が多すぎる\n");exit(2);} S.q[S.nq++]=r; }
// 高さ h の下りの A 払い: 帰りの上り ret[h] の証人は、下りと帰りの間（履歴）か、下りより前（請求）
// blk: 高い束の残り（s2, n2）をそのあとに足す
static void fin(St&S,const E*s2,const E*n2){ if(!s2){check(S,0);return;} pre(S,*s2,*n2); int i=Y-1+OF; S.pr[i]=S.mm[i]; S.Up[i]=S.U[i]; S.rA[Y+OF]=S.A;S.rN[Y+OF]=S.N; if(cost(S)<K)go(S); }
static void reqA(St&S,int h,const E*s2=0,const E*n2=0){ int L=h-2; if(L<LO){fin(S,s2,n2);return;} int i=h+OF;
  for(int k=S.rh[i];k<S.hn;k++)if(hist[k].u==L){ E V=add(hist[k].A,S.rA[i],-1); E n=add(hist[k].N,S.rN[i],-1); V=add(V,n,-L); V.c+=1; long lo,hi; rng(S,V,lo,hi);
      if(lo>0||hi<0)continue; if(lo==0&&hi==0){fin(S,s2,n2);return;}
      St T=S; if(T.ne<12){T.eq[T.ne++]=V; if(prop(T))fin(T,s2,n2);} else {capn++;fin(T,s2,n2);} }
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
  bool isx=must(h), t1o=t1ok(h);
  // B だけ
  if(OKG('b')&&!inQ&&!isx){ St T=S; T.c[i]+=1;T.mm[i]+=1;T.bu[i]=1; put(T,"b"); if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2<=Y){addreq(T,h+2,h,true);T.fB=h;} check(T,0);} }
  // D_2
  if(type2?!inQ:!(isx||(t1o&&!inQ)))return;
  if(OKG('d')){ St T=S; T.mm[i]+=1; T.bu[i]=1; T.found|=1<<i; put(T,"d"); if(cost(T)<K){ T.maxh=min(T.maxh,h+1); if(h+2<=Y){addreq(T,h+2,h,true);T.fB=h;} reqA(T,h);} }
}
static int newvar(St&S,int lb,int ub){ if(S.nv>=NV){fprintf(stderr,"変数が足りない\n");exit(2);} S.lb[S.nv]=lb;S.ub[S.nv]=ub; return S.nv++; }
// 補題 S の検査（q = x−6 ∈ T_2）: true なら、この状態を通る語は Σ c′ < K にならない。proof.md §4
// nd6, dj: 一番左の x−4 の時刻 F より前にある深い束（変数 j の番号、j=0 の束は −1）
static bool lemS(const St&S,int co){ settop(S); int i=LO+OF; if(!Q[i-1])return false; int un=(S.mm[i]-3*S.U[i])-(S.pr[i]-3*S.Up[i]); /* F より前の下りの本数 */ if(un<=0)return false;
  int l=0,t=0; for(int h=LO+1;h<0;h++)l+=LB(S,h); for(int h=0;h<Y;h++)t+=LB(S,h); int rem=K-1-t-l; // c′(LO) はこれ以下でなければならない
  int p=S.pr[i]+3*(S.U[i]-S.Up[i]); if(rem<p)return true; if(rem>p||S.c[i]<=rem||S.mm[i]<=rem)return false;
  // rem = p: F = f_{x−4}、A_− = 4、窓の外の下りは F より後のものだけ、D_0 も見えたものだけ、D_2(LO) = 1
  if(un>3)return true; int dv=-1; for(int k=0;k<S.nd6;k++)if(S.dj[k]>=0){if(dv>=0)return true; dv=S.dj[k];}
  if(dv<0)return false; St T=S; for(int k=dv;k<dv+2;k++){ if(T.lb[k]>2||T.ub[k]<2)return true; T.lb[k]=T.ub[k]=2; } return !prop(T); }
static long long sk=0;
#ifdef GUIDE
static long gst=0; static int gmin; // 通った状態の数、一番左まで行けた時刻
#endif
static void go(St&S){ nodes++; int co=cost(S); if(co>=K||dead(S))return;
#ifdef GUIDE
  // なぞる検査では葉で止まらず、語の最初まで進む。どの状態でも切られてはいけない
  if(lemS(S,co)||pruned(S,co))return; gst++; gmin=min(gmin,S.t); if(S.t==0&&S.nq==0&&(S.found&needT)==needT)leaves++;
#else
  if(S.nq==0&&(S.found&needT)==needT){ if(lemS(S,co)){sk++;return;} leaves++; if(leaves<=maxprint){printf("生き残り cost=%d %s |",cost(S),trs); for(int i=0;i<S.nv;i++)printf(" z%d∈[%d,%d]",i,S.lb[i],S.ub[i]>=INF?-1:S.ub[i]); for(int e=0;e<S.ne;e++){printf(" | %d",S.eq[e].c);for(int i=0;i<S.nv;i++)if(S.eq[e].v[i])printf("%+dz%d",S.eq[e].v[i],i);printf("=0");} printf("\n");} return; }
  if(pruned(S,co))return;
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
        if(z){int j=newvar(T,j0,j1),B=newvar(T,B0,B1); /* b=j+B */ n.v[j]=2; a.v[j]=2*(LO-1)-1; a.v[B]=-1; T.dj[T.nd6]=j; } else T.dj[T.nd6]=-1; T.nd6++;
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
      if(S.maxh>=Y){ St T=S; int a=newvar(T,a0,a1),bb=newvar(T,b0,b1);
#ifdef GUIDE
        const char gg=gk[S.t-1]; T.t=q+1;
#endif
        E s=K0(Y-1),n=K0(1); s.v[a]=2*Y-1;n.v[a]=2; s.v[bb]=2*Y+1;n.v[bb]=2;
        // 先に請求（下りの払い）を付けるので、最後の時刻→残りの順に足す
        E s1=K0(Y-1),n1=K0(1); pre(T,s1,n1); T.u=h; for(int k=LO;k<Y;k++)if(k<h)T.pr[k+OF]=T.mm[k+OF],T.Up[k+OF]=T.U[k+OF]; T.nd6=0; if(tr)sprintf(b," ^%d",h);if(tr)put(T,b);
        int i=h+OF; bool inQ=Q[i]; E s2=add(s,s1,-1),n2=add(n,n1,-1);
        for(int k=0;k<4;k++){ if(!OKG("uabd"[k]))continue; St W=T; char m[2]={"uabd"[k],0};
          if(k>=2){ if(W.bu[i])continue; W.bu[i]=1; W.maxh=min(W.maxh,h+1); W.ub[bb]=0; if(W.lb[bb]>0)continue; }
          bool isx=(h==0&&g>0);
          if(k==2&&(inQ||isx))continue;
          if(k==3){ if(t2?!inQ:!(isx||(g==0&&!inQ)))continue; W.found|=1<<i; }
          W.c[i]+=k==0?4:k==3?0:1; W.mm[i]+=k==0?4:1; W.U[i]+=k==0; put(W,m); if(cost(W)>=K)continue;
          if(k==1||k==3)reqA(W,h,&s2,&n2); else fin(W,&s2,&n2); }
      } } }
}

static void run(int a0,int a1,int b0,int b1,int t){
  needT=0; if(g>0)needT|=1<<OF; if(L1)needT|=1<<(OF-1); for(int h=LO;h<Y;h++)if(Q[h+OF])needT|=1<<(h+OF);
  static St S; memset(&S,0,sizeof S); S.maxh=Y+1; S.fB=-1; S.t=t;
  // 時刻 d_y+1（高さ Y−1）の上りの請求。証人の高さ Y−2
  S.u=Y-1; R r; r.V=K0(1); r.L=Y-2;r.B=false; S.q[S.nq++]=r;
  pre(S,K0(Y),K0(1)); // d_y
  int a=newvar(S,a0,a1),bb=newvar(S,b0,b1); E s=K0(Y-1),n=K0(1); s.v[a]=2*Y-1;n.v[a]=2; s.v[bb]=2*Y+1;n.v[bb]=2; pre(S,s,n); S.u=Y-1; S.nd=1; S.rA[Y+OF]=S.A;S.rN[Y+OF]=S.N; put(S,"y");
  go(S); }
#ifdef GUIDE
// 標準入力の各行 "g x 語 u,a,b,d の払いの列（上りは .）" をなぞる。払いは guide.py が作る
int main(){ static char w[9000],k[9000]; int gg,x; long n=0,bad=0,over=0; K=1000000;maxprint=0;useS=getenv("US")!=0; 
  while(scanf("%d %d %8999s %8999s",&gg,&x,w,k)==4){ if(gg!=g||!DT){free(DT);DT=0;g=Y=gg;table();} g=Y=gg; gn=strlen(w); gu[0]=-x; for(int i=0;i<gn;i++){gw[i]=w[i];gk[i]=k[i];gu[i+1]=gu[i]+(w[i]=='+'?1:-1);} 
    int sum[40]={0}; memset(Q,0,sizeof Q); int dy=-1;
    for(int i=0;i<gn;i++)if(w[i]=='-'){int h=gu[i]; if(h==Y&&k[i]=='d'&&w[i+1]=='+')dy=i; if(k[i]=='d'&&w[i+1]=='-'&&h>=LO-1&&h<Y&&(h<Y-1||dy<0))Q[h+OF]=1; /* Y−1 の D_2 が d_y より後なら Q に入れない（README） */ if(h>=LO&&h<Y)sum[h+OF]+=k[i]=='u'?4:k[i]=='d'?0:1;}
    L1=false; for(int i=0;i+1<gn;i++)if(gu[i]==-1&&w[i]=='-'&&k[i]=='d'&&w[i+1]=='+'&&g>0)L1=true;
    int tot=0; for(int h=LO;h<Y;h++)tot+=sum[h+OF]-2*Q[h+OF-1]; if(dy<0){printf("d_y が無い\n");bad++;continue;}
    int q=dy-1,na=-1,nb=0; while(q>=0&&gu[q]>=Y-1){na+=gu[q]==Y-1;nb+=gu[q]==Y+1;q--;}
    leaves=0; K=tot+1; run(na,na,nb,nb,q+1); n++; if(!leaves){bad++; if(bad<5)printf("切られた g=%d x=%d 和=%d %s\n",g,x,tot,w);} }
  printf("なぞった組 %ld 切られた %ld 状態 %ld\n",n,bad,gst); return bad>0; }
#else
int main(int ac,char**av){ g=atoi(av[1]);Y=g;K=atoi(av[2]); if(strcmp(av[3],"-")){char b[99];strcpy(b,av[3]);for(char*p=strtok(b,",");p;p=strtok(0,","))Q[atoi(p)+OF]=1;}
  if(ac>4&&atoi(av[4]))useS=0; if(ac>5){maxprint=atoi(av[5]);tr=maxprint>0;}
  L1=getenv("L1")!=0; if(L1&&(g<2||Q[OF-1])){puts("L1 は g≥2、−1 ∉ Q のときだけ");return 2;}
  table(); run(0,INF,0,INF,0);
  printf("%sg=%d K=%d Q=%s 節点 %lld 生き残り %lld 補題Sで消えた %lld 式あふれ %lld LP %lld うち解なし %lld 桁あふれ %lld\n",L1?"x−1∈T_1 ":"",g,K,av[3],nodes,leaves,sk,capn,lpn,lpcut,lpof); return leaves?1:0; }
#endif
