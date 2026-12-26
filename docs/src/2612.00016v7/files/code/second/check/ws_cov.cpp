// わりふ: c/proof.md・last2/proof.md（と論文 §2・§5.1・§6.1・§6.7、b2/proof.md §2〜4）の文だけから書いた 2 つ目の探索。
// c/back・last2/back のソースは読んでいない。
// 変数の表し方: 変数はすべて 0 以上の整数で上限なし。生きている量（請求 V・P_h・内側の候補・方程式・深い塊の j,b）は
// 「定数の列 + 列の集まりの 0 以上の整数結合」。同じ列は 1 本に、ほかの列の和・倍で書ける列は除く（どちらも取れる値の集合を変えない）。
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cstddef>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <ctime>
#include <sys/resource.h>
#include <pthread.h>
#include <sys/prctl.h>
using namespace std;
typedef uint64_t u64; typedef __int128 i128;
const int NL=16, TR=15, MAXV=14;            // 列0=定数, 1..14=変数, 15=本当の値（語をなぞる時だけ）
const int MH=11, NCAND=3, NREQ=10, NEQ=8, NBLK=3;
struct alignas(32) Row{ int16_t a[NL]; };
static int trueC[16]; static long cov[80]; static const char*covn[80];
#define COV(i,nm,cond) do{ covn[i]=nm; if(cond) cov[i]++; }while(0)  // なぞる語の本当の c′（高さごと）
static void die(const char*m){ printf("止まった: %s\n",m); fflush(stdout); exit(3);}
// ---- 実行ごとの定数（高さは LO を 0 とする番号）
int LO,Yh,Y,K; unsigned Qm,REQm,FORBm; bool Qlow; int order_; 
int Wcap=20; bool trace=getenv("TRACE"); int useKinds=7; int mutate_=0; bool printAll=false;
static inline bool qh(int h){ return h==0?Qlow:((Qm>>(h-1))&1); }   // h-1 が Q か
struct State{
  int8_t u,H; bool dn,wait3,mn,gd; uint16_t used,need,Afree,Pk;
  int8_t nc; int8_t A1[MH],A2[MH],e[MH],W[MH],bd[MH]; int8_t g; bool blkover;
  int8_t ncand[MH]; int8_t nreq,neq,nblk; int8_t rL[NREQ]; bool rB[NREQ];
  int gt; int gsteps;
  Row P[MH], req[NREQ], eq[NEQ], blk[NBLK][2], cand[MH][NCAND];
};
template<class F> static inline void eachRow(State&s,F f){
  for(unsigned m=s.Pk;m;m&=m-1) f(s.P[__builtin_ctz(m)]);
  for(int i=0;i<s.nreq;i++) f(s.req[i]);
  for(int i=0;i<s.neq;i++) f(s.eq[i]);
  for(int i=0;i<s.nblk;i++){ f(s.blk[i][0]); f(s.blk[i][1]); }
  for(int h=2;h<Y;h++) for(int i=0;i<s.ncand[h];i++) f(s.cand[h][i]);
}
static inline State* cp(State*d,const State&s){
  memcpy(d,&s,offsetof(State,P)); 
  for(unsigned m=s.Pk;m;m&=m-1){int h=__builtin_ctz(m); d->P[h]=s.P[h];}
  for(int i=0;i<s.nreq;i++) d->req[i]=s.req[i];
  for(int i=0;i<s.neq;i++) d->eq[i]=s.eq[i];
  for(int i=0;i<s.nblk;i++){ d->blk[i][0]=s.blk[i][0]; d->blk[i][1]=s.blk[i][1]; }
  for(int h=2;h<Y;h++) for(int i=0;i<s.ncand[h];i++) d->cand[h][i]=s.cand[h][i];
  return d;
}
static inline Row konst(int c){ Row r; memset(&r,0,sizeof r); r.a[0]=c; r.a[TR]=c; return r; }
// ---- 統計
u64 nodes=0,hits=0,cutRel[3]={0,0,0},dropReq=0,dropEq=0,dropCand=0,lpCalls=0,lpCut=0,twCut=0,bigSkip=0,evict_=0;
// ---- 乱数
u64 R1[4096],R2_[4096];
static inline u64 mix(u64 x){ x^=x>>32; x*=0xd6e8feb86659fd93ULL; x^=x>>32; x*=0xd6e8feb86659fd93ULL; x^=x>>32; return x; }
static void initR(){ u64 z=0x9E3779B97F4A7C15ULL*77; auto nx=[&](){ z+=0x9E3779B97F4A7C15ULL; u64 x=z; x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL; x=(x^(x>>27))*0x94D049BB133111EBULL; return x^(x>>31);}; for(int i=0;i<4096;i++){R1[i]=nx()|1;R2_[i]=nx()|1;} }
// ---- 方程式
static inline int igcd(int a,int b){ a=abs(a);b=abs(b); while(b){int t=a%b;a=b;b=t;} return a; }
// 変数の列 v を消す（値 0）
static void killCol(State&s,int v){ eachRow(s,[&](Row&r){ r.a[v]=0; }); }
// 列 v の変数 = c + Σ k_i n_i を代入。溢れそうなら false（何もしない）
static bool substCol(State&s,int v,const int*k){ // k[0]=定数, k[i]=列 i の係数, k[v]=0
  bool ok=true;
  eachRow(s,[&](Row&r){ int m=r.a[v]; if(m) for(int i=0;i<=MAXV;i++) if(k[i]&&i!=v){ long x=r.a[i]+(long)m*k[i]; if(x>25000||x<-25000) ok=false; } });
  if(!ok) {bigSkip++; return false;}
  eachRow(s,[&](Row&r){ int m=r.a[v]; if(m){ for(int i=0;i<=MAXV;i++) if(k[i]&&i!=v) r.a[i]+=m*k[i]; r.a[v]=0; } });
  return true;
}
static void delEq(State&s,int i){ s.eq[i]=s.eq[--s.neq]; }
// 1 本ずつ見て分かることを使い切る。解なしなら false
static bool simplifyEq(State&s){
  bool ch=true;
  while(ch){ ch=false;
    for(int i=0;i<s.neq;i++){
      Row&r=s.eq[i]; int np=0,nn=0,g=0,lp=0,ln=0; int c=r.a[0];
      for(int v=1;v<=MAXV;v++){ int x=r.a[v]; if(x>0){np++;lp=v;g=igcd(g,x);} else if(x<0){nn++;ln=v;g=igcd(g,x);} }
      if(s.gd && r.a[TR]!=0) return false;      // 語をなぞる時: 本当の値が 0 でない枝は語の枝ではない
      if(np+nn==0){ if(c) return false; delEq(s,i); i--; ch=true; continue; }
      if(c%g) return false;
      if(g>1){ for(int v=0;v<=MAXV;v++) r.a[v]/=g; c=r.a[0]; }
      if(np==0){ for(int v=0;v<=MAXV;v++) r.a[v]=-r.a[v]; c=-c; swap(np,nn); lp=ln; }
      if(nn==0){
        if(c>0) return false;
        if(c==0){ Row q=r; delEq(s,i); for(int v=1;v<=MAXV;v++) if(q.a[v]) killCol(s,v); ch=true; break; }
        if(np==1){ int k[NL]={0}; k[0]=-c; int v=lp; Row q=r; delEq(s,i); if(!substCol(s,v,k)){ s.eq[s.neq++]=q; continue;} ch=true; break; }
        bool kk=false; for(int v=1;v<=MAXV;v++) if(r.a[v]>-c){ killCol(s,v); kk=true; }
        if(kk){ ch=true; break; }
        continue;
      }
      int sg=0,v=0;
      if(np==1&&r.a[lp]==1&&c<=0){ sg=1; v=lp; } else if(nn==1&&r.a[ln]==-1&&c>=0){ sg=-1; v=ln; }
      if(sg){ int k[NL]={0}; for(int w=0;w<=MAXV;w++) if(w!=v) k[w]=-sg*r.a[w];
        Row q=r; delEq(s,i); if(!substCol(s,v,k)){ s.eq[s.neq++]=q; continue;} ch=true; break; }
    }
  }
  return true;
}
// 2 本以上残った時: 有理数の非負解があるか（整数だけの単体法、128bit。溢れたら「ある」）
struct LPKey{ u64 a,b; bool operator==(const LPKey&o)const{return a==o.a&&b==o.b;} };
struct LPH{ size_t operator()(const LPKey&k)const{return k.a;} };
unordered_map<LPKey,bool,LPH> lpCache;
static bool lpFeasible(const vector<vector<long>>&M0){ // 行: 定数, 係数…。 Σ a n = -c, n>=0
  int m=M0.size(), n=M0[0].size()-1;
  vector<vector<i128>> T(m+1,vector<i128>(n+m+1,0)); vector<int> bas(m);
  for(int i=0;i<m;i++){ long rhs=-M0[i][0]; int sg=rhs<0?-1:1; T[i][n+m]=(i128)sg*rhs; for(int j=0;j<n;j++) T[i][j]=(i128)sg*M0[i][j+1]; T[i][n+i]=1; bas[i]=n+i; }
  for(int j=0;j<=n+m;j++){ i128 x=0; for(int i=0;i<m;i++) x+=T[i][j]; if(j>=n&&j<n+m) x=0; T[m][j]=x; }
  i128 D=1; const i128 LIM=((i128)1)<<62;
  for(int it=0;it<400;it++){
    int e=-1; for(int j=0;j<n;j++) if(T[m][j]>0){e=j;break;}
    if(e<0) return T[m][n+m]==0;
    int l=-1; for(int i=0;i<m;i++) if(T[i][e]>0){ if(l<0){l=i;continue;} i128 a=T[i][n+m]*T[l][e], b=T[l][n+m]*T[i][e]; if(a<b||(a==b&&bas[i]<bas[l])) l=i; }
    if(l<0) return true; // 起こらない
    i128 pv=T[l][e];
    for(int i=0;i<=m;i++) if(i!=l){ i128 f=T[i][e]; for(int j=0;j<=n+m;j++){ i128 x=T[i][j]*pv-f*T[l][j]; x/=D; if(x>LIM||x<-LIM) return true; T[i][j]=x; } }
    D=pv; bas[l]=e;
  }
  return true;
}
static bool zSolvable(vector<vector<long>> M){ // Σ a n = -c が整数（符号自由）で解けるか。列の基本変形
  int m=M.size(), n=M[0].size()-1; vector<long> x; int col=1; vector<long> rhs(m); 
  for(int i=0;i<m;i++) rhs[i]=-M[i][0];
  for(int i=0;i<m;i++){
    while(true){ int p=-1,cnt=0; for(int j=col;j<=n;j++) if(M[i][j]){cnt++; if(p<0||labs(M[i][j])<labs(M[i][p])) p=j;}
      if(cnt==0) break;
      if(cnt==1){ for(int k=0;k<m;k++) swap(M[k][p],M[k][col]); break; }
      for(int j=col;j<=n;j++) if(j!=p&&M[i][j]){ long f=M[i][j]/M[i][p]; for(int k=0;k<m;k++){ M[k][j]-=f*M[k][p]; if(labs(M[k][j])>(1L<<40)) return true; } } }
    if(col<=n&&M[i][col]){ if(rhs[i]%M[i][col]) return false; long f=rhs[i]/M[i][col]; for(int k=0;k<m;k++){ rhs[k]-=f*M[k][col]; if(labs(rhs[k])>(1L<<40)) return true; } col++; }
    else if(rhs[i]) return false;
  }
  return true;
}
static bool eqFeasible(const State&s){ // simplifyEq のあと
  if(s.neq<2) return true;
  u64 ha=0,hb=0; u64 inv[NEQ]; int ord[NEQ];
  for(int i=0;i<s.neq;i++){ u64 x=mix((u64)(int64_t)s.eq[i].a[0]*R1[1]+7); for(int v=1;v<=MAXV;v++) if(s.eq[i].a[v]) x+=mix((u64)(int64_t)s.eq[i].a[v]*R1[2]+3); inv[i]=x; ord[i]=i; }
  sort(ord,ord+s.neq,[&](int a,int b){return inv[a]<inv[b];});
  for(int v=0;v<=MAXV;v++){ u64 x=0,y=0; bool nz=false; for(int i=0;i<s.neq;i++){ int64_t c=s.eq[ord[i]].a[v]; if(c)nz=true; x+=(u64)c*R1[10+i]; y+=(u64)c*R2_[10+i]; } if(!nz) continue; ha+=mix(x+(v==0)); hb+=mix(y+3*(v==0)); }
  LPKey k{ha+s.neq,hb}; auto it=lpCache.find(k); if(it!=lpCache.end()) return it->second;
  lpCalls++;
  vector<vector<long>> M(s.neq,vector<long>(1)); for(int i=0;i<s.neq;i++) M[i][0]=s.eq[i].a[0];
  for(int v=1;v<=MAXV;v++){ bool nz=false; for(int i=0;i<s.neq;i++) if(s.eq[i].a[v]) nz=true; if(nz) for(int i=0;i<s.neq;i++) M[i].push_back(s.eq[i].a[v]); }
  bool r=lpFeasible(M)&&zSolvable(M); if(!r) lpCut++;
  if(lpCache.size()>4000000) lpCache.clear();
  lpCache[k]=r; return r;
}
static bool addEq(State&s,const Row&r){ if(s.neq==NEQ){ dropEq++; return !(s.gd&&r.a[TR]!=0); } s.eq[s.neq++]=r; return simplifyEq(s); }
// ---- 行の符号
static inline bool canZero(const Row&r){ int c=r.a[0]; if(!c) return true; for(int v=1;v<=MAXV;v++) if(c>0?r.a[v]<0:r.a[v]>0) return true; return false; } // 定数 0、または定数と逆の符号の係数がある
static inline bool isConst(const Row&r){ for(int v=1;v<=MAXV;v++) if(r.a[v]) return false; return true; }
static inline bool allNeg(const Row&r){ if(r.a[0]>=0) return false; for(int v=1;v<=MAXV;v++) if(r.a[v]>0) return false; return true; }
static inline bool allPos(const Row&r){ if(r.a[0]<=0) return false; for(int v=1;v<=MAXV;v++) if(r.a[v]<0) return false; return true; }
static inline int maxPend(const State&s){ int p=-1; if(s.need) p=31-__builtin_clz(s.need); for(int i=0;i<s.nreq;i++) p=max(p,(int)s.rL[i]); if(s.wait3) p=Y+1; return p; }
// ---- 正規形。戻り値 false = 死んだ状態。delta に費用の増えを足す。key を作る
struct Key{ u64 a,b; };
static void clearBlk(State&s){ s.g=0; s.nblk=0; s.blkover=false; }
static bool rawMode=false; static int badClean=0;   // 検査用: rawMode = 使わないはずのデータを消さずに探す
static bool settle(State&s,int&delta,Key*key,bool raw=rawMode){
  if(s.H>Y+1) s.H=Y+1;
  // 請求
  for(int i=0;i<s.nreq;i++){
    int L=s.rL[i]; if(L>s.H) return false;
    if(s.H<=L&&allNeg(s.req[i])) return false;
    if(s.rB[i]&&allPos(s.req[i])) return false;
  }
  int pend=maxPend(s); if(pend>s.H) return false;
  // 必ず前に来る高さより下の下りは、窓の外と数える
  for(int h=0;h<Y;h++) if((h<pend||(mutate_==9&&h==pend))&&s.e[h]){ if(s.gd){ COV(65,"pending で e→p",true); COV(66,"pending で e→p (wait3 から)",s.wait3); COV(67,"pending で e→p (高さ LO, Qlow)",h==0&&Qlow); } s.A2[h]+=s.e[h]; s.e[h]=0; }
  if(pend>0) clearBlk(s);
  // 費用
  for(int h=0;h<Y;h++) if(qh(h)){
    int x=s.A2[h]; if(h==0) x+=max(0,max(s.e[0]-3-(mutate_==1?-1:0),s.g-1+(mutate_==2?1:0)));
    int b=max((int)s.A1[h],x); if(s.gd&&b>0){ COV(62,"Lemma W の項で費用",h==0&&x>s.A2[h]&&x>=s.A1[h]); COV(63,"p+3m0 の側で費用",x>s.A1[h]); COV(64,"c-2 の側で費用",s.A1[h]>x); } if(b>0){ delta+=b; s.bd[h]+=b; s.A1[h]-=b; s.A2[h]-=b; }
    bool keep = h<=s.H || (h>=1&&((s.need>>(h-1))&1));
    if(raw) keep=true;
    if(!keep){ s.A1[h]=s.A2[h]=-99; s.e[h]=0; }
    if(!raw&&h>=s.H&&h>0) s.e[h]=0;
  }
  // 使わないものを消す
  if(!raw) for(int h=0;h<=Y+1;h++) if(h>s.H) s.used|=1<<h;
  int u=s.u;
  if(badClean==1&&!raw) s.dn=false;
  if(s.dn&&!raw){ int v=u+1; if(v>min((int)s.H,Y-1)||((s.used>>v)&1)||(((FORBm>>v)&1)&&!((Qm>>v)&1))||pend>v+1) s.dn=false; }
  for(int h=0;h<=Y+1;h++){
    bool canA=h>u&&h>=2&&h<=min((int)s.H,Y-1);
    bool canB=h>u&&h>=2&&h<=s.H+2&&!((s.used>>(h-2))&1)&&pend<h&&!(h==Y+1&&s.wait3);
    bool pk=(s.Pk>>h)&1;
    if(canA&&!pk) s.Afree|=1<<h;
    if(!canA&&!raw) s.Afree&=~(1<<h);
    if(canA&&!((s.Afree>>h)&1)){
      int n=0; bool fr=false;
      for(int i=0;i<s.ncand[h];i++){ Row&c=s.cand[h][i]; if(isConst(c)){ if(c.a[0]==0) fr=true; continue; } if(!canZero(c)) continue;
        bool dup=false; for(int j=0;j<n;j++) if(!memcmp(s.cand[h][j].a,c.a,2*(MAXV+1))) dup=true; if(dup) continue; if(n!=i) s.cand[h][n]=c; n++; }
      s.ncand[h]=n; if(fr){ s.Afree|=1<<h; s.ncand[h]=0; }
    } else if(h<MH&&!raw) s.ncand[h]=0;
    if(badClean==2&&!raw&&canB&&!canA) s.Pk&=~(1<<h);
    if(!raw&&pk&&!((canA&&!((s.Afree>>h)&1))||canB)) s.Pk&=~(1<<h);
  }
  for(int q=0;q<Y;q++) if(!(q<=Y-3&&((Qm>>q)&1)&&((s.need>>q)&1))) { if(!raw) s.W[q]=0; } else if(badClean==3&&!raw) s.W[q]=min((int)s.W[q],4); else if(s.W[q]>Wcap) s.W[q]=Wcap;
  // 請求の重なり
  if(!raw) for(int i=0;i<s.nreq;i++) for(int j=0;j<s.nreq;j++) if(i!=j&&s.rL[i]==s.rL[j]&&!memcmp(s.req[i].a,s.req[j].a,2*(MAXV+1))&&(s.rB[i]||!s.rB[j])){
    int l=--s.nreq; if(j!=l){ s.req[j]=s.req[l]; s.rL[j]=s.rL[l]; s.rB[j]=s.rB[l]; } i=-1; break; }
  if(!eqFeasible(s)) return false;
  // 列: 行に順位をつけ、線形なハッシュで比べる
  const Row* rp[96]; int id[96]; int n=0;
  auto inv=[&](const Row&r){ u64 x=mix((u64)(int64_t)r.a[0]*R1[5]+11); for(int v=1;v<=MAXV;v++) if(r.a[v]) x+=mix((u64)(int64_t)r.a[v]*R1[6]+13); return x; };
  // まず列の重複を今の並びで除く
  auto colpass=[&](bool dedupe){
    u64 h1[NL]={0},h2[NL]={0};
    for(int i=0;i<n;i++){ u64 a=R1[id[i]],b=R2_[id[i]]; for(int v=0;v<=MAXV;v++){ int64_t c=rp[i]->a[v]; h1[v]+=(u64)c*a; h2[v]+=(u64)c*b; } }
    if(dedupe){
      int keepc[NL],nk=0; bool del[NL]={0};
      for(int v=1;v<=MAXV;v++){ if(!h1[v]&&!h2[v]){del[v]=true;continue;} for(int w=1;w<v;w++) if(!del[w]&&h1[w]==h1[v]&&h2[w]==h2[v]) {del[v]=true;break;} }
      if(!raw||s.nc>8) for(int v=1;v<=MAXV;v++) if(!del[v]){ // 倍・2本の和
        for(int w=1;w<=MAXV&&!del[v];w++) if(w!=v&&!del[w]){
          for(int m=2;m<=6;m++) if(h1[w]*m==h1[v]&&h2[w]*m==h2[v]){del[v]=true;break;}
          for(int z=w+1;z<=MAXV&&!del[v];z++) if(z!=v&&!del[z]&&h1[w]+h1[z]==h1[v]&&h2[w]+h2[z]==h2[v]) del[v]=true; } }
      for(int v=1;v<=MAXV;v++) if(!del[v]) keepc[nk++]=v;
      bool same=true; for(int i=0;i<nk;i++) if(keepc[i]!=i+1) same=false;
      for(int v=nk+1;v<=MAXV&&same;v++) if(h1[v]||h2[v]) same=false;
      if(!same) eachRow(s,[&](Row&r){ Row q=r; for(int i=0;i<nk;i++) r.a[i+1]=q.a[keepc[i]]; for(int i=nk+1;i<=MAXV;i++) r.a[i]=0; });
      s.nc=nk;
    } else {
      u64 a=mix(h1[0]+12345),b=mix(h2[0]+54321);
      for(int i=0;i<n;i++){ a+=R1[2048+id[i]]; b+=R2_[2048+id[i]]; }
      for(int v=1;v<=s.nc;v++){ a+=mix(h1[v]); b+=mix(h2[v]*3+1); }
      key->a=a; key->b=b; }
  };
  auto push=[&](const Row&r,int i){ rp[n]=&r; id[n++]=i; };
  // 番号: P 0..15, 候補 16+h*8+rank, 請求 128+(L*2+B)*16+rank, 方程式 600+rank, 塊 700+rank*2
  auto collect=[&](bool ranked){ n=0;
    for(unsigned m=s.Pk;m;m&=m-1){int h=__builtin_ctz(m); push(s.P[h],h);}
    for(int h=2;h<Y;h++) if(s.ncand[h]){ int k=s.ncand[h]; int o[NCAND]; u64 iv[NCAND]; for(int i=0;i<k;i++){o[i]=i; iv[i]=ranked?inv(s.cand[h][i]):0;} if(ranked) sort(o,o+k,[&](int a,int b){return iv[a]<iv[b];}); for(int i=0;i<k;i++) push(s.cand[h][o[i]],16+h*8+i); }
    if(s.nreq){ int o[NREQ]; u64 iv[NREQ]; for(int i=0;i<s.nreq;i++){o[i]=i; iv[i]=ranked?inv(s.req[i]):0;}
      if(ranked) sort(o,o+s.nreq,[&](int a,int b){ int x=s.rL[a]*2+s.rB[a],y=s.rL[b]*2+s.rB[b]; return x!=y?x<y:iv[a]<iv[b];});
      for(int i=0;i<s.nreq;i++) push(s.req[o[i]],128+(s.rL[o[i]]*2+s.rB[o[i]])*16+i); }
    if(s.neq){ int o[NEQ]; u64 iv[NEQ]; for(int i=0;i<s.neq;i++){ o[i]=i; if(ranked){ iv[i]=inv(s.eq[i]); Row q=s.eq[i]; for(int v=0;v<NL;v++) q.a[v]=-q.a[v]; u64 x=inv(q); if(x<iv[i]){ iv[i]=x; s.eq[i]=q; } } else iv[i]=0; }
      if(ranked) sort(o,o+s.neq,[&](int a,int b){return iv[a]<iv[b];}); for(int i=0;i<s.neq;i++) push(s.eq[o[i]],600+i); }
    if(s.nblk){ int o[NBLK]; u64 iv[NBLK]; for(int i=0;i<s.nblk;i++){o[i]=i; iv[i]=ranked?inv(s.blk[i][0])*3+inv(s.blk[i][1]):0;} if(ranked) sort(o,o+s.nblk,[&](int a,int b){return iv[a]<iv[b];}); for(int i=0;i<s.nblk;i++){ push(s.blk[o[i]][0],700+2*i); push(s.blk[o[i]][1],701+2*i);} }
  };
  collect(false); colpass(true);
  eachRow(s,[&](Row&r){ if(r.a[0]>20000||r.a[0]<-20000) die("数が大きすぎる"); });
  if(key){
    collect(true); colpass(false);
    u64 d=0,f=0; auto put=[&](u64 x){ d=mix(d*0x9E3779B97F4A7C15ULL+x+1); f=mix(f*0xC2B2AE3D27D4EB4FULL+x+77); };
    put((u64)(uint8_t)s.u|(u64)(uint8_t)s.H<<8|(u64)s.dn<<16|(u64)s.wait3<<17|(u64)s.mn<<18|(u64)s.blkover<<19|(u64)(uint8_t)s.g<<24|(u64)s.used<<32|(u64)s.need<<48);
    put((u64)s.Afree|(u64)s.Pk<<16|(u64)s.nreq<<32|(u64)s.neq<<40|(u64)s.nblk<<48);
    u64 x=0; for(int h=0;h<Y;h++) if(qh(h)) x=x*1099511628211ULL+((uint8_t)s.A1[h]|(uint8_t)s.A2[h]<<8|(uint8_t)s.e[h]<<16|1<<24), put(x);
    x=0; for(int q=0;q<Y;q++) x=x*31+(uint8_t)s.W[q]; put(x); x=0; for(int q=0;q<Y;q++) x=x*37+(uint8_t)s.W[q]; put(x);
    key->a=mix(key->a^d); key->b=mix(key->b+f);
  }
  return true;
}
// ---- 表
struct Ent{ u64 a; uint64_t b; }; // b の下 16 bit = lb, ub
Ent*T; u64 Tmask;
static Ent* find(const Key&k){ u64 i=k.a&Tmask; u64 t=k.b>>16; for(int j=0;j<16;j++){ Ent&e=T[(i+j)&Tmask]; if(e.a==k.a&&(e.b>>16)==t) return &e; } return nullptr; }
static void store(const Key&k,int lb,int ub){ // lb: rho>=lb。ub: rho<ub（255=不明）
  Ent*e=find(k); if(!e){ u64 i=k.a&Tmask; int best=999; for(int j=0;j<16;j++){ Ent&x=T[(i+j)&Tmask]; if(!x.a&&!x.b){e=&x;best=-1;break;} int l=x.b&255; if(l<best){best=l;e=&x;} } if(best>=0) evict_++; e->a=k.a; e->b=(k.b>>16<<16)|(255<<8); }
  int l=e->b&255,uu=(e->b>>8)&255; if(lb>l) l=lb; if(ub<uu) uu=ub; e->b=(e->b>>16<<16)|(uu<<8)|l; }
// ---- 語をなぞる
struct Guide{ vector<int> h; string ch; /* 各時刻の下りの払い n(なし)a b d */ } G;
static vector<string> path;
static bool search(const State&s,const Key&k,int b,int depth);
// ---- 動き
struct Ctx{ int b; int depth; bool found; };
// 新しい時刻に着いたあと: 高さ u の請求を閉じる枝分かれ → 正規形 → 続ける
static void arrive(State&s,int delta,Ctx&c,int from,const string*lab){
  if(c.found) return;
  if(s.gsteps&1){ s.gsteps=0; if(!simplifyEq(s)) return; }   // 高い塊の B の条件式をここで解く
  for(int i=from;i<s.nreq;i++) if(s.rL[i]==s.u){
    Row r=s.req[i];
    if(isConst(r)){ if(r.a[0]==0){ if(s.gd){ COV(60,"請求を定数 0 で閉じる A",!s.rB[i]); COV(61,"請求を定数 0 で閉じる B",s.rB[i]); } int l=--s.nreq; if(i!=l){ s.req[i]=s.req[l]; s.rL[i]=s.rL[l]; s.rB[i]=s.rB[l]; } i--; } continue; }
    if(!canZero(r)) continue;
    State s2; cp(&s2,s); int l=--s2.nreq; if(i!=l){ s2.req[i]=s2.req[l]; s2.rL[i]=s2.rL[l]; s2.rB[i]=s2.rB[l]; }
    if(addEq(s2,r)){ if(s2.gd){ COV(58,"請求を式で閉じる A",!s.rB[i]); COV(59,"請求を式で閉じる B",s.rB[i]); } arrive(s2,delta,c,i,lab); }
    if(c.found) return;
  }
  Key k; bool alive=settle(s,delta,&k);
  if(trace&&s.gd){ printf("  t=%d u=%d H=%d need=%x wait3=%d 費用+%d 残り%d %s 請求",s.gt,s.u+LO,s.H+LO,s.need,s.wait3,delta,c.b,alive?"":"死"); for(int i=0;i<s.nreq;i++) printf(" (%d%s: %d 真%d)",s.rL[i]+LO,s.rB[i]?"B":"",s.req[i].a[0],s.req[i].a[TR]); puts(""); }
  if(!alive) return;
  if(delta>=c.b) return;
  if(s.gd) for(int h=0;h<Y;h++) if(s.bd[h]>trueC[h]) return;   // 高さごとの下限が本当の値を超えた枝は切れたと数える
  if(printAll) path.push_back(lab?*lab:"");
  if(search(s,k,c.b-delta,c.depth+1)){ c.found=true; return; }
  if(printAll) path.pop_back();
}
static inline void visit(State&s,int v){ // 高さ v の時刻を読んだ
  for(int h=0;h<v&&h<Y;h++) if(s.e[h]){ s.A2[h]+=s.e[h]; s.e[h]=0; }
  if(v>=1) clearBlk(s);
}
static inline void addDown(State&s,int h,char ch,int&delta){
  int c= ch=='n'?4: ch=='d'?0:1;
  if(qh(h)){ s.A1[h]+=c; if(ch=='n') s.A2[h]+=3; s.e[h]+=1; if(ch=='b'&&(mutate_==14||!((FORBm>>h)&1))) s.A2[h]+=1; }
  else { delta+=c; s.bd[h]+=c; }
}
static inline void stepRows(State&s,int v){ // 高さ v の時刻を 1 つ足す（請求と P）
  for(int i=0;i<s.nreq;i++){ int d=v-s.rL[i]; s.req[i].a[0]+=d; s.req[i].a[TR]+=d; }
  for(unsigned m=s.Pk;m;m&=m-1){ int h=__builtin_ctz(m); int d=v-(h-2); s.P[h].a[0]+=d; s.P[h].a[TR]+=d; }
}
static inline void noteCand(State&s,int v){ int h=v+2; if(h<=min((int)s.H,Y-1)&&((s.Pk>>h)&1)&&!((s.Afree>>h)&1)){
  const Row&r=s.P[h]; if(isConst(r)){ if(r.a[0]==0){ s.Afree|=1<<h; s.ncand[h]=0; } return; }
  if(!canZero(r)) return;
  if(s.ncand[h]==NCAND){ dropCand++; s.Afree|=1<<h; s.ncand[h]=0; return; } // 入りきらない: A の条件ごと外す
  s.cand[h][s.ncand[h]++]=r; } }
static inline void dropLowP(State&s,int v){ for(int h=0;h<=v;h++){ s.Pk&=~(1<<h); s.Afree&=~(1<<h); if(h<MH) s.ncand[h]=0; } }
static void addReq(State&s,int L,bool B,const Row&r){ if(s.nreq==NREQ){ dropReq++; return; } s.rL[s.nreq]=L; s.rB[s.nreq]=B; s.req[s.nreq++]=r; }
// 払いの種類ごとに許されるか。typeII: 下りの次も下り
static bool chargeOK(const State&s,int h,char ch,bool typeII){
  if(ch=='n'||ch=='a') return true;
  if((s.used>>h)&1) return false;
  bool q=(Qm>>h)&1, rq=(REQm>>h)&1, fb=(FORBm>>h)&1;
  if(ch=='b') return !q&&!rq;
  if(typeII) return q;
  return !q&&!fb;
}
static void afterB(State&s,int h,char ch){ // B を使った（b か d）
  s.used|=1<<h; s.H=min((int)s.H,h+1);
  if(ch=='d'){ bool had=(s.need>>h)&1; s.need&=~(1<<h);
    if(had&&((Qm>>h)&1)&&h<=Y-3){ int x=s.W[h]-(mutate_==3?3:4); if(x>0) s.A2[h+1]+=x; } }
}
// 高さ v（Y-2 以下）の下りの時刻を足す。s は（深い塊があればそれを足し終えた）親の写し
static void downTo(const State&s0,int v,bool typeII,int delta0,Ctx&c,const string&lab,char want){
  for(char ch: {'d','a','b','n'}){
    if(c.found) return; if(want&&want!=ch) continue; if(!chargeOK(s0,v,ch,typeII)) continue;
    int delta=delta0; State s; cp(&s,s0); addDown(s,v,ch,delta); if(delta>=c.b) continue;
    bool A=ch=='a'||ch=='d',B=ch=='b'||ch=='d'; if(s0.gd){ COV(46,"下り d Type II",ch=='d'&&typeII); COV(47,"下り d Type II 高さ y-2",ch=='d'&&typeII&&v==Y-2); COV(48,"下り d Type I (REQ 以外)",ch=='d'&&!typeII&&!((REQm>>v)&1)); COV(49,"下り b",ch=='b'); COV(50,"下り b 高さ y-2",ch=='b'&&v==Y-2); COV(51,"下り b/d で P_{v+2} あり",B&&((s0.Pk>>(v+2))&1)); COV(52,"下り b/d で P_{v+2} なし",B&&!((s0.Pk>>(v+2))&1)); COV(53,"Lemma AR の項 >0",ch=='d'&&((Qm>>v)&1)&&v<=Y-3&&s.W[v]+0>4); COV(54,"下り d Type II 高さ y-2 順2",ch=='d'&&typeII&&v==Y-2&&!((s0.used>>(Y-1))&1)==false); COV(55,"下り d Type II 高さ LO (x+LO が Q)",ch=='d'&&typeII&&v==0); }
    bool condA=A&&v>=2&&!((s.Afree>>v)&1)&&((s.Pk>>v)&1);
    for(int q=v+1;q<=Y-3;q++) if(((Qm>>q)&1)&&((s.need>>q)&1)) s.W[q]=min(100,s.W[q]+q-v);
    stepRows(s,v); visit(s,v); s.u=v; s.dn=true;
    Row PA; if(condA){ PA=s.P[v]; if(mutate_==5){PA.a[0]++;} } int nca=condA?s.ncand[v]:0; Row cs[NCAND]; for(int i=0;i<nca;i++) cs[i]=s.cand[v][i];
    dropLowP(s,v); 
    if(B){ if(s.gd) COV(75,"B の請求 高さ y-2 (P_y)",v==Y-2&&((s.Pk>>(v+2))&1)); if((s.Pk>>(v+2))&1){ Row pb=s.P[v+2]; if(mutate_==6) pb.a[0]++; addReq(s,v,true,pb); } afterB(s,v,ch); }
    noteCand(s,v);
    string l2; if(printAll) l2=lab+to_string(v+LO)+(ch=='n'?"u":string(1,ch));
    if(!condA){ arrive(s,delta,c,0,&l2); continue; }
    for(int i=0;i<nca&&!c.found;i++){ State t; cp(&t,s); if(addEq(t,cs[i])){ if(t.gd) COV(56,"A の証人が内側の候補（式で）",true); arrive(t,delta,c,0,&l2);} }
    if(c.found) return;
    if(s.gd) COV(57,"A の請求を開く",true); addReq(s,v-2,false,PA); arrive(s,delta,c,0,&l2);
  }
}
// 新しい変数の列を用意
static int newVar(State&s){ if(s.nc>=MAXV) die("変数が足りない"); return ++s.nc; }
struct Lin{ int c; int v[4]; int k[4]; int val[4]; int n; Lin(int c0=0):c(c0),n(0){} Lin& add(int var,int kk,int vv){ v[n]=var;k[n]=kk;val[n]=vv;n++; return *this;} };
static inline void addLin(Row&r,const Lin&l,int m){ int t=l.c*m; r.a[0]+=t; for(int i=0;i<l.n;i++){ r.a[l.v[i]]+=l.k[i]*m; t+=l.k[i]*l.val[i]*m; } r.a[TR]+=t; }
static Row toRow(const Lin&l){ Row r; memset(&r,0,sizeof r); addLin(r,l,1); return r; }
// 深い塊 + その前の LO の下り
static void deep(const State&s0,Ctx&c){
  int gj=-1,gb=0,gt2=0; char want=0;
  if(s0.gd){ int t=s0.gt-1; int j2=0; while(t>=0&&G.h[t]<0){ gb+=-1-G.h[t]; j2++; t--; } if(t<0||j2==0) return; if(j2%2==0) die("塊の長さ"); gj=(j2-1)/2; gt2=t; want=G.ch[t]; }
  for(int kind=0;kind<3;kind++){
    if(c.found) return;
    if(s0.gd&&kind!=min(gj,2)) continue;
    State s; cp(&s,s0); s.gt=gt2;
    Lin J(kind),B(kind); 
    if(kind==2){ int a=newVar(s),b=newVar(s); int v1=gj-2,v2=(gb-gj)/2; J.add(a,1,v1); B.add(a,1,v1).add(b,2,v2); if(mutate_==4) B.c+=1; }
    if(kind==1&&s0.gd&&gb!=1) die("j=1 なのに b!=1");
    auto app=[&](Row&r,int L){ // (2j+1)(-1-L) - b
      addLin(r,J,2*(-1-L)); addLin(r,Lin(1),-1-L); addLin(r,B,-1); };
    for(int i=0;i<s.nreq;i++) app(s.req[i],s.rL[i]);
    for(unsigned m=s.Pk;m;m&=m-1){ int h=__builtin_ctz(m); app(s.P[h],h-2); }
    for(int q=0;q<=Y-3;q++) if(((Qm>>q)&1)&&((s.need>>q)&1)) s.W[q]=min(100,s.W[q]+(2*kind+1)*(q+1)+kind+(mutate_==7));
    if(Qlow&&kind>0){ s.g++; if(s.mn&&!s.blkover){ if(s.nblk==NBLK){ s.nblk=0; s.blkover=true; } else { s.blk[s.nblk][0]=toRow(J); s.blk[s.nblk][1]=toRow(B); s.nblk++; } } }
    if(s0.gd){ COV(36,"深い塊 j=0",kind==0); COV(37,"深い塊 j=1",kind==1); COV(38,"深い塊 j>=2",kind==2); COV(39,"深い塊 j>=1 で Qlow",kind>0&&Qlow); COV(40,"LO の下りが d (Type II, 深い塊の前)",want=='d'&&kind>0); COV(41,"LO の下りが d (Type I)",want=='d'&&kind==0); COV(42,"LO の下りが b",want=='b'); COV(43,"深い塊で W が動く",({bool z=false; for(int q=0;q<=Y-3;q++) if(((Qm>>q)&1)&&((s.need>>q)&1)) z=true; z;})); COV(44,"深い塊 Qlow で 2 個目以上 (g>=2)",Qlow&&s.g>=2); COV(45,"深い塊 Qlow で e0>=3",Qlow&&s.e[0]>=3); } downTo(s,0,kind>0,0,c,kind==0?". ":kind==1?"[1] ":"[~] ",want);
  }
}
// 高い塊（右端の下りは Y-1 から）。start: 0 = ふつう, 1 = 順1 の始まり(右端 d_y), 2 = 順2 の始まり(右端 d_{y-1})
// 順1 の始まりの場合分け sm: 0 = y+1 をまだ読んでいない塊で最初に訪れる, 1 = この塊が最初の訪問を含む, 2 = yf, 3 = yg
static int gFst=-1; // 語の f_{y+1}（なぞる時）
static void high(const State&s0,Ctx&c,int start,int sm){
  int R=s0.gt-1,L=0; int cn1=0,cn2=0,cn3=0; char want=0; 
  if(s0.gd){ if(start) R=s0.gt; L=R; if(L<0) return; while(L>0&&G.h[L-1]>=Y-1) L--; if(L==0&&G.h[0]!=Y-1) return; /* 塊の途中で語が始まる */
    for(int t=L;t<=R;t++){ if(G.h[t]==Y-1)cn1++; else if(G.h[t]==Y)cn2++; else cn3++; } want=G.ch[R]; }
  const bool gd=s0.gd;
  auto finish=[&](State&s,const Lin&n1,const Lin&n2,const Lin&n3,bool vy,int delta,int fix/*0 なし 1 決める*/,const Lin&pf,const Row*dyreq,const string&lab,char ch){
    for(int i=0;i<s.nreq;i++){ int B=s.rL[i]; addLin(s.req[i],n1,Y-1-B); addLin(s.req[i],n2,Y-B); addLin(s.req[i],n3,Y+1-B); }
    for(unsigned m=s.Pk;m;m&=m-1){ int h=__builtin_ctz(m); int B=h-2; addLin(s.P[h],n1,Y-1-B); addLin(s.P[h],n2,Y-B); addLin(s.P[h],n3,Y+1-B); }
    visit(s,vy?Y:Y-1); s.u=Y-1; s.dn=false; s.gt=L;
    Row PA; bool A=(ch=='a'||ch=='d')&&start==0; bool condA=A&&Y-1>=2&&!((s.Afree>>(Y-1))&1)&&((s.Pk>>(Y-1))&1);
    int nca=condA?s.ncand[Y-1]:0; Row cs[NCAND]; for(int i=0;i<nca;i++) cs[i]=s.cand[Y-1][i];
    if(condA) PA=s.P[Y-1];
    dropLowP(s,Y-1);
    if(vy||mutate_==10){ s.P[Y]=konst(1); s.Pk|=1<<Y; }
    if(fix){ s.P[Y+1]=toRow(pf); s.Pk|=1<<(Y+1); s.wait3=false; s.H=min((int)s.H,Y); }
    if(dyreq){ addReq(s,Y-2,false,*dyreq); s.need&=~(1<<Y); }
    if(!condA){ arrive(s,delta,c,0,&lab); return; }
    for(int i=0;i<nca&&!c.found;i++){ State t; cp(&t,s); if(addEq(t,cs[i])) arrive(t,delta,c,0,&lab); }
    if(c.found) return;
    addReq(s,Y-3,false,PA); arrive(s,delta,c,0,&lab);
  };
  if(start==1){
    State s; cp(&s,s0); int k=cn1-1; string lab="始1:"+to_string(sm);
    // 右端の d_y は請求 (y-2, 3) として s0 に入っている。残りの時刻: y-1 が k+1, y が k+b', y+1 が b'
    if(sm==0){ s.wait3=true; s.H=Y+1; int a=newVar(s),b=newVar(s); Lin n1(1),n2(0),n3(0); n1.add(a,1,k); n2.add(a,1,k).add(b,1,cn3); n3.add(b,1,cn3); finish(s,n1,n2,n3,true,0,0,Lin(),nullptr,lab,0); }
    else if(sm==1){ // k=q+k2, b'=1+b2
      int gq=0; if(gd){ if(gFst<0||gFst<L||gFst>R) return; for(int t=L;t<gFst;t++) if(G.h[t]==Y) gq++; gq--; }
      s.H=Y; int q=newVar(s),k2=newVar(s),b2=newVar(s); Lin n1(1),n2(1),n3(1); n1.add(q,1,gq).add(k2,1,k-gq); n2.add(q,1,gq).add(k2,1,k-gq).add(b2,1,cn3-1); n3.add(b2,1,cn3-1);
      Lin pf(1); pf.add(q,1,gq); finish(s,n1,n2,n3,true,0,1,pf,nullptr,lab,0); }
    else { s.H=Y; int a=newVar(s); Lin n1(1),n2(0); n1.add(a,1,k); n2.add(a,1,k); int delta=0;
      if(sm==2){ int f=newVar(s); int gf=0; if(gd){ for(int t=R+1;t<gFst-1;t++) if(G.h[t]==Y) gf++; } Lin p(mutate_==12?3:2); p.add(f,1,gf); s.P[Y+1]=toRow(p); s.Pk|=1<<(Y+1);
        // finish の中で塊の分（y が k 回で +k）が足される
      } else { if(qh(Y-1)) s.A1[Y-1]+=1; else { delta+=1; s.bd[Y-1]+=1; } }
      finish(s,n1,n2,Lin(),true,delta,0,Lin(),nullptr,lab,0); }
    return;
  }
  // ふつうの塊と順2 の始まり
  int H=s0.H;
  bool typeII=s0.dn;
  for(char ch: {'d','a','b','n'}){
    if(c.found) return;
    if(start==2){ if(ch!='d') continue; }
    else { if(gd&&want!=ch) continue; if(!chargeOK(s0,Y-1,ch,typeII)) continue; if((ch=='d'||ch=='b')&&s0.wait3) continue; }
    bool B=(ch=='b'||ch=='d')&&start==0;
    int delta=0; State s; cp(&s,s0); if(start==0) addDown(s,Y-1,ch,delta); if(delta>=c.b) continue;
    int H2=H; if(B){ H2=min(H,Y); }
    bool condB=B&&((s0.Pk>>(Y+1))&1);
    string nm; if(printAll) nm=string("^")+to_string(Y-1+LO)+(ch=='n'?"u":string(1,ch));
    int a=cn2-cn3; // y からの下りの数
    if(B) afterB(s,Y-1,ch);
    // (i) y を訪れない
    if((!gd||a==0)){ State t; cp(&t,s); bool ok=true; if(condB) ok=addEq(t,s0.P[Y+1]); if(gd){ COV(10,"塊(0) 順2の始まり",start==2); COV(11,"塊(0) B で条件つき (k=0,a=0)",condB&&ok); COV(12,"塊(0) wait3 中",s0.wait3); COV(13,"塊(0) y-1 の下りが d で P_{y+1} 不明",B&&!condB); } if(ok) finish(t,Lin(1),Lin(),Lin(),false,delta,0,Lin(),nullptr,nm+"(0)",ch); }
    if(c.found) return; if(H2<Y) continue; if(gd&&a==0) continue;
    // (ii) y を訪れる
    if(s0.wait3){
      int gq=0; bool infix=false; if(gd){ infix=gFst>=L&&gFst<=R; if(infix){ for(int t=L;t<gFst;t++) if(G.h[t]==Y) gq++; gq--; } }
      if(!gd||!infix){ State t; cp(&t,s); int v=newVar(t),w=newVar(t); Lin n1(2),n2(1),n3(0); n1.add(v,1,a-1); n2.add(v,1,a-1).add(w,1,cn3); n3.add(w,1,cn3); if(gd){ COV(14,"wait3 の塊(最初でない)",true); COV(15,"wait3 の塊(最初でない) y+1 を訪れる",cn3>0); COV(16,"wait3 の塊(最初でない) y+1 を 2 回以上",cn3>1); } finish(t,n1,n2,n3,true,delta,0,Lin(),nullptr,nm+"(y)",ch); }
      if(c.found) return;
      if(!gd||infix){ State t; cp(&t,s); int q=newVar(t),v=newVar(t),w=newVar(t); int va=a-1-gq; Lin n1(2),n2(2),n3(1); n1.add(q,1,gq).add(v,1,va); n2.add(q,1,gq).add(v,1,va).add(w,1,cn3-1); n3.add(w,1,cn3-1);
        if(gd){ COV(17,"wait3 の塊(最初の訪問を含む)",true); COV(18,"同 q>0",gq>0); COV(19,"同 y+1 を 2 回以上",cn3>1); COV(20,"同 f の後に y の下りが 2 回以上",va>0); COV(21,"同 右端の下りが a",ch=='a'); COV(22,"同 右端の下りが u",ch=='n'); } Lin pf(mutate_==8?2:1); pf.add(q,1,gq); finish(t,n1,n2,n3,true,delta,1,pf,nullptr,nm+"(y!)",ch); }
      continue;
    }
    if(gd&&cn3) die("y+1 が残っている");
    if(condB){ // V0 + k = 0, 0<=k<=a, a>=1。 k=0 と k>=1 に分ける
      const Row&V0=s0.P[Y+1];
      { State t; cp(&t,s); int v=newVar(t); if(gd&&V0.a[TR]==0){ COV(23,"B(y-1) k=0 で y を訪れる塊",true); } if(addEq(t,V0)){ { Lin n1(2),n2(1); n1.add(v,1,a-1); n2.add(v,1,a-1); finish(t,n1,n2,Lin(),true,delta,0,Lin(),nullptr,nm+"(yk0)",ch);} } }
      if(c.found) return;
      { State t; cp(&t,s); int v=newVar(t),w=newVar(t); int gk=gd?-V0.a[TR]:1; if(gd&&gk>=1&&gk<=a){ COV(24,"B(y-1) k>=1",true); COV(25,"B(y-1) k>=2",gk>=2); COV(26,"B(y-1) k<a",gk<a); } if(!gd||(gk>=1&&gk<=a)){ Row e=V0; Lin kk(1); kk.add(v,1,gk-1); 
          // 先に塊の量を足してから方程式を加える（方程式の代入が列を書き替えるため）
          Lin n1(2),n2(1); n1.add(v,1,gk-1).add(w,1,a-gk); n2.add(v,1,gk-1).add(w,1,a-gk);
          addLin(e,kk,1); t.eq[t.neq==NEQ?NEQ-1:t.neq]=e; if(t.neq==NEQ) dropEq++; else t.neq++;
          // finish → arrive の前に簡約する必要があるので、ここでは遅らせて settle 前の arrive で行う
          t.gsteps|=1; finish(t,n1,n2,Lin(),true,delta,0,Lin(),nullptr,nm+"(yk)",ch); } }
      continue;
    }
    bool needY=(s0.need>>Y)&1; int dy=-1; if(gd&&needY){ for(int t=L;t<=R;t++) if(G.h[t]==Y&&G.ch[t]=='d') dy=t; }
    if(gd&&dy<0){ COV(33,"ふつうの y を訪れる塊",true); COV(34,"同 d_y 未読のまま (順2)",needY); COV(35,"同 B(y-1) で P 不明",B); } if(!gd||dy<0){ State t; cp(&t,s); int v=newVar(t); Lin n1(2),n2(1); n1.add(v,1,a-1); n2.add(v,1,a-1); finish(t,n1,n2,Lin(),true,delta,0,Lin(),nullptr,nm+"(y)",ch); }
    if(c.found) return;
    if(needY&&(!gd||dy>=0)){ // d_y を含む: 右に m+1 個の y-1 と m 個の y（m>=1）、左に n+1 組
      int gm=1,gn=0; if(gd){ gm=(R-dy-1)/2; gn=(dy-L-1)/2; if(gm<1) die("d_y が Type I でない"); }
      if(gd){ COV(28,"d_y を含む塊",true); COV(29,"同 順2 の始まりの塊",start==2); COV(30,"同 左に 1 組より多い (n>0)",gn>0); COV(31,"同 右に m>1",gm>1); COV(32,"同 右端の下りが a/u",start==0&&ch!='d'); } State t; cp(&t,s); int m=newVar(t),nn=newVar(t); Lin n1(3),n2(2); n1.add(m,1,gm-1).add(nn,1,gn); n2.add(m,1,gm-1).add(nn,1,gn);
      Lin r(mutate_==13?3:4); r.add(nn,3,gn); Row dr=toRow(r); finish(t,n1,n2,Lin(),true,delta,0,Lin(),&dr,nm+"(dy)",ch); }
  }
}
static void expand(const State&s,Ctx&c){
  int u=s.u; bool onlyUp=u==Y-1,onlyDown=false;
  for(int i=0;i<s.nreq;i++) if(s.rB[i]){ if(u==s.rL[i]) onlyDown=true; else onlyUp=true; }
  bool gd=s.gd; int nx=gd?(s.gt>0?G.h[s.gt-1]:-1000):0; if(gd&&s.gt==0) return;
  if(u==0&&!onlyDown&&!onlyUp&&(!gd||nx<0)) deep(s,c);
  if(c.found) return;
  if(u>0&&!onlyDown&&(!gd||nx==u-1)){
    int v=u-1; State t; cp(&t,s); t.gt=s.gt-1; stepRows(t,v); 
    if(u>=2&&u-2<=Y-3) t.W[u-2]=0;
    for(int q=v+1;q<=Y-3;q++) if(((Qm>>q)&1)&&((t.need>>q)&1)) t.W[q]=min(100,t.W[q]+q-v);
    visit(t,v); t.u=v; t.dn=false; dropLowP(t,v);
    t.P[u]=konst(1); t.Pk|=1<<u; t.Afree&=~(1<<u); t.ncand[u]=0;
    noteCand(t,v); string l; if(printAll) l=to_string(v+LO); arrive(t,0,c,0,&l);
  }
  if(c.found||onlyUp) return;
  if(u+1<=min((int)s.H,Y-2)&&(!gd||nx==u+1)){ State t; cp(&t,s); t.gt=s.gt-1; downTo(t,u+1,s.dn,0,c,"",gd?G.ch[s.gt-1]:0); }
  if(c.found) return;
  if(u==Y-2&&s.H>=Y-1&&(!gd||nx==Y-1)) high(s,c,0,0);
}
// ---- 窓の検査 (Test W)
static bool testW(const State&s,int b){ // true = 語が通れるかもしれない
  if(!Qlow||s.u!=0||s.e[0]==0||s.blkover) return true;
  int n=s.e[0]; int r=b-1-s.A2[0]-(mutate_==11); // 費用に数えた分を 0 とする相対の値
  if(r<0) return false; if(r>4) return true;
  int nb=s.nblk, sg=n-nb; if(s.gd){ COV(68,"Test W が働く (r<=4)",true); COV(69,"Test W 塊あり",nb>0); COV(70,"Test W 塊 2 個以上",nb>1); COV(71,"Test W r<=1",r<=1);} 
  // sin = 1 回だけの塊のうち窓の中の数
  struct Ch{int kind,j,b;}; vector<Ch> opt; opt.push_back({0,0,0});
  for(int bb=1;bb<=r;bb++) for(int j=1;j<=bb;j++) if((bb-j)%2==0&&bb<=j*j) opt.push_back({1,j,bb});
  for(int bb=4;bb<=r+4;bb++) for(int j=2;j<=bb;j++) if((bb-j)%2==0&&bb<=j*j) opt.push_back({2,j,bb});
  int pick[NBLK]={0};
  while(true){
    int out=0,in=0,un=0,val=0; for(int i=0;i<nb;i++){ const Ch&o=opt[pick[i]]; if(o.kind==0) out++; else { in++; un+=o.kind==1?o.b:o.b-4; if(o.kind==2) val++; } }
    if(val<=1&&out+un<=r) for(int si=0;si<=sg;si++){
      int tot=out+(sg-si)+max(un,max(0,in+si-3)); if(tot>r) continue;
      State t; cp(&t,s); bool ok=true;
      Row rows[NBLK][2]; for(int i=0;i<nb;i++){ rows[i][0]=s.blk[i][0]; rows[i][1]=s.blk[i][1]; }
      if(t.neq+2*nb>NEQ) return true;
      for(int i=0;i<nb;i++) if(opt[pick[i]].kind){ for(int z=0;z<2;z++){ Row q=rows[i][z]; int vv=z?opt[pick[i]].b:opt[pick[i]].j; q.a[0]-=vv; q.a[TR]=0; t.eq[t.neq++]=q; } }
      t.gd=false; ok=simplifyEq(t)&&eqFeasible(t); if(ok) return true;
    }
    int i=0; while(i<nb&&++pick[i]==(int)opt.size()) pick[i++]=0; if(i==nb) break;
  }
  return false;
}
// ---- 忘れた状態
static bool relax(const State&s,int kind,int i,State&t,Key&k,int&delta){
  cp(&t,s); t.mn=t.gd=false; t.nblk=0; t.neq=0; t.blkover=false; t.gsteps=0;
  if(kind!=1){ t.Pk=0; for(int h=0;h<MH;h++) t.ncand[h]=0; }
  if(kind<2) t.nreq=0;
  else { Row r=s.req[i]; int g=0; bool p=false,n=false; for(int v=1;v<=MAXV;v++){ g=igcd(g,r.a[v]); if(r.a[v]>0)p=true; if(r.a[v]<0)n=true; }
    Row q=konst(0); int c=r.a[0]; if(p&&n) c=((c%g)+g)%g; q.a[0]=c; if(p) q.a[1]=g; if(n) q.a[p?2:1]=-g; t.req[0]=q; t.rL[0]=s.rL[i]; t.rB[0]=s.rB[i]; t.nreq=1; }
  return settle(t,delta,&k);
}
static bool sameKey(const Key&a,const Key&b){ return a.a==b.a&&a.b==b.b; }
struct Au{int lb,ub;}; static unordered_map<LPKey,Au,LPH> au; static u64 auConf=0,auMulti=0; static unordered_map<LPKey,u64,LPH> auFirst;
static void audit(const State&s,const Key&k,int lb,int ub){ // 正規形の鍵でまとめて、下限と上限が食い違わないか
  State c; cp(&c,s); int d=0; Key nk; if(!settle(c,d,&nk,false)||d) die("検査: 正規形にしたら死んだか費用が増えた");
  LPKey q{nk.a,nk.b}; auto&a=au.emplace(q,Au{0,255}).first->second; bool was=a.lb>=a.ub; a.lb=max(a.lb,lb); a.ub=min(a.ub,ub); if(!was&&a.lb>=a.ub) auConf++;
  auto f=auFirst.emplace(q,k.a); if(!f.second&&f.first->second!=k.a&&f.first->second){ auMulti++; f.first->second=0; } }
static bool atLeast(const State&s,const Key&k,int b,int depth){ // rho(s) >= b を示せるか
  int lb=0,ub=255; if(Ent*e=find(k)){ lb=e->b&255; ub=(e->b>>8)&255; }
  if(lb>=b) return true; if(ub<=b) return false;
  size_t n0=path.size(); for(int t=max(lb,0)+1;t<=b;t++) if(search(s,k,t,depth+1)){ path.resize(n0); return false; }
  return true;
}
time_t t0; double limitSec=0; static bool relax(const State&s,int kind,int i,State&t,Key&k,int&delta);
bool tabCheck=false; unsigned tQm; bool tQlow; int tOrder; long tabN=0,tabHit=0,tabViol=0,tabRel=0,tabRelHit=0,tabRelViol=0,tabRelDead=0,tabSmall=0;

static bool search(const State&s,const Key&k,int b,int depth){
  nodes++; if((nodes&0xFFFFF)==0){ if(limitSec&&difftime(time(0),t0)>limitSec){ printf("時間切れ 節点 %lu\n",nodes); exit(4);} }
  if(depth>20000) die("深すぎる");
  bool term=s.nreq==0&&s.need==0;
  if(term&&s.gd){ COV(72,"終わりの状態",true); COV(73,"終わりの状態 u=LO で e0>0, Qlow",Qlow&&s.u==0&&s.e[0]>0); COV(74,"終わりの状態 語の頭より後 (gt>0)",s.gt>0); } if(term){ if(s.mn&&!testW(s,b)){ twCut++; return false; } if(!s.gd||true) return true; }
  bool memo=!s.gd;
  bool forced=s.u==Y-1;
  if(s.gd&&tabCheck&&!forced){ tabN++; if(b<=14) tabSmall++;
    if(Ent*e=find(k)){ tabHit++; if((int)(e->b&255)>=b){ tabViol++; if(tabViol<4) printf("表の誤り: 道の上の状態の下限 %d >= 残り %d (t=%d u=%d)\n",(int)(e->b&255),b,s.gt,s.u+LO); } }
    for(int kind=0;kind<3;kind++){ int m=kind==2?s.nreq:1; for(int i=0;i<m;i++){ State t; Key kt; int d=0; bool alive=relax(s,kind,i,t,kt,d); tabRel++;
      if(!alive||d){ tabRelDead++; if(tabRelDead<4) printf("表の誤り: 忘れた状態が死んだ/費用が増えた kind=%d\n",kind); continue; }
      if(Ent*e=find(kt)){ tabRelHit++; if((int)(e->b&255)>=b){ tabRelViol++; if(tabRelViol<4) printf("表の誤り: 忘れた状態の下限 %d >= 残り %d kind=%d (t=%d u=%d)\n",(int)(e->b&255),b,kind,s.gt,s.u+LO); } } } } }
  if(!forced){
    if(memo) if(Ent*e=find(k)){ int lb=e->b&255,ub=(e->b>>8)&255; if(lb>=b){hits++;return false;} if(!s.mn&&ub<=b){hits++;return true;} }
    State t; Key kt;
    bool plain=s.nreq==0&&s.neq==0;
    for(int z=0;z<3;z++){ int kind=z==0?0:z==1?2:1; if(!((useKinds>>kind)&1)) continue;
      if(kind==1&&plain&&!s.mn&&!s.gd) continue;
      int m=kind==2?s.nreq:1;
      for(int i=0;i<m;i++){ int d=0; bool alive=relax(s,kind,i,t,kt,d); 
        bool cut=!alive; if(alive){ if(d) die("忘れたら費用が増えた"); if(sameKey(kt,k)) continue; cut=atLeast(t,kt,b,depth); }
        if(cut){ cutRel[kind]++; if(memo) store(k,b,255); return false; } } }
  }
  Ctx c{b,depth,false}; expand(s,c);
  if(rawMode&&!forced&&memo&&!s.mn){ if(c.found) audit(s,k,0,b); else audit(s,k,b,255); }
  if(!forced&&memo){ if(c.found) { if(!s.mn) store(k,0,b); } else store(k,b,255); }
  return c.found;
}
// ---- 始まり
static void base(State&s){ memset(&s,0,sizeof s); s.mn=Qlow; for(int h=0;h<Y;h++) if(qh(h)){ s.A1[h]=-2; s.A2[h]=(((FORBm>>h)&1)&&!((Qm>>h)&1)&&h<=Y-2)?1:0; }
  s.need=Qm|REQm; }
static bool runOrder(int o,int k,bool gd,int tstart){
  int modes=o==1?4:1;
  for(int sm=0;sm<modes;sm++){
    if(gd&&o==1){ int want; // 語の場合分け
      if(gFst<=tstart){ int L=tstart; while(L>0&&G.h[L-1]>=Y-1) L--; want=gFst>=L?1:0; }
      else { bool dwn=false; for(int t=tstart+1;t<gFst&&t+1<(int)G.h.size();t++) if(G.h[t]==Y-1&&G.h[t+1]==Y-2) dwn=true; want=dwn?3:2; }
      if(want!=sm) continue; }
    State s; base(s); s.gd=gd; s.gt=tstart; Ctx c{k,0,false}; path.clear(); if(gd){ COV(0,"順1 sm=0 (y+1 は左の塊)",o==1&&sm==0); COV(1,"順1 sm=1 (最後の塊に f)",o==1&&sm==1); COV(2,"順1 yf",o==1&&sm==2); COV(3,"順1 yg",o==1&&sm==3); COV(4,"順2",o==2); COV(5,"順1 yg で y-2 が Q",o==1&&sm==3&&qh(Y-1)); COV(6,"順2 で y-2 が Q",o==2&&qh(Y-1)); COV(7,"Qlow の位置",Qlow); }
    if(o==1){ s.need&=~(1<<Y); addReq(s,Y-2,false,konst(3)); s.H=Y+1; high(s,c,1,sm); }
    else { s.need&=~(1<<(Y-1)); s.H=Y; s.used|=1<<(Y-1); if(qh(Y-1)) s.e[Y-1]=1;
      // d_{y-1}: 請求 (y-3, V)。V は塊の最後の時刻を足す前で 1（塊の量は high が足す）
      if(Y-3>=0) addReq(s,Y-3,false,konst(1)); high(s,c,2,0); }
    if(c.found) return true;
  }
  return false;
}
static unsigned parseSet(const char*p,bool&low){ unsigned m=0; low=false; if(!strcmp(p,"-")||!*p) return 0; while(*p){ char*e; int h=strtol(p,&e,10); if(e==p) die("集合"); if(h==LO-1) low=true; else if(h<LO||h>LO+12) die("高さ"); else m|=1u<<(h-LO); p=e; if(*p==',') p++; } return m; }
static int runMain(int argc,char**argv);
static int AC; static char**AV; static int RET;
static void* th(void*){ RET=runMain(AC,AV); return 0; }
#include "guide.h"
static int runMain(int argc,char**argv){
  // ws LO REQ FORB Q 順 K [bits=26] [opt...]   /  ws guide LO REQ FORB ファイル
  initR(); t0=time(0);
  int bits=26; for(int i=1;i<argc;i++){ if(!strncmp(argv[i],"bits=",5)) bits=atoi(argv[i]+5); if(!strncmp(argv[i],"limit=",6)) limitSec=atof(argv[i]+6); if(!strncmp(argv[i],"kinds=",6)) useKinds=atoi(argv[i]+6); if(!strncmp(argv[i],"mut=",4)) mutate_=atoi(argv[i]+4); if(!strcmp(argv[i],"path")) printAll=true; if(!strcmp(argv[i],"raw")) rawMode=true; if(!strncmp(argv[i],"badclean=",9)) badClean=atoi(argv[i]+9); }
  T=(Ent*)calloc(1ull<<bits,16); if(!T) die("表"); Tmask=(1ull<<bits)-1;
  bool l; bool gm=!strcmp(argv[1],"guide"); if(gm){ argv++; argc--; }
  LO=atoi(argv[1]); REQm=parseSet(argv[2],l); FORBm=parseSet(argv[3],l); Y=31-__builtin_clz(REQm); Yh=Y+LO; if(!((REQm>>(Y-1))&1)) die("y-1 が送り手でない");
  if(gm){ int sc=0; unsigned sd=1; for(int i=5;i<argc;i++){ if(!strncmp(argv[i],"secs=",5)) sc=atoi(argv[i]+5); if(!strncmp(argv[i],"seed=",5)) sd=atoi(argv[i]+5); } return runGuide(argv[4],sc,sd); }
  Qm=parseSet(argv[4],Qlow); if(Qm&REQm) die("Q と REQ が重なる");
  order_=atoi(argv[5]); K=atoi(argv[6]); Wcap=K+4; int from=1; for(int i=7;i<argc;i++) if(!strncmp(argv[i],"from=",5)) from=atoi(argv[i]+5);
  int res=-1; for(int k=from;k<=K;k++) if(runOrder(order_,k,false,0)){ res=k-1; break; }
  printf("LO=%d REQ=%s FORB=%s Q=%s 順%d %s%d%s 節点 %lu 的中 %lu 忘れて切った %lu/%lu/%lu 窓 %lu LP %lu/%lu 外した 請求%lu 式%lu 候補%lu 代入%lu 上書き %lu %ld秒\n",LO,argv[2],argv[3],argv[4],order_,res<0?"下限 ":"続け方あり 値=",res<0?K:res,res<0?" 以上":"",nodes,hits,cutRel[0],cutRel[1],cutRel[2],twCut,lpCut,lpCalls,dropReq,dropEq,dropCand,bigSkip,evict_,(long)(time(0)-t0));
  for(int i=7;i<argc;i++) if(!strncmp(argv[i],"tab=",4)){ tabCheck=true; tQm=Qm; tQlow=Qlow; tOrder=order_; setenv("RELMAX","-1",1); int sc=20; unsigned sd=1; for(int j=7;j<argc;j++){ if(!strncmp(argv[j],"secs=",5)) sc=atoi(argv[j]+5); if(!strncmp(argv[j],"seed=",5)) sd=atoi(argv[j]+5); }
    nodes=0; if(getenv("MUT0")) mutate_=0; runGuide(argv[i]+4,sc,sd); printf("表の検査: 道の上の状態 %ld（残り 14 以下 %ld）、表にあった %ld、誤り %ld / 忘れた状態 %ld、表にあった %ld、誤り %ld、死んだ %ld\n",tabN,tabSmall,tabHit,tabViol,tabRel,tabRelHit,tabRelViol,tabRelDead); }
  if(rawMode) printf("鍵の検査: 正規形 %zu 種、2 つ以上の生の状態が重なったもの %lu、食い違い %lu\n",au.size(),auMulti,auConf);
  if(res>=0&&printAll){ for(auto&x:path) printf("%s ",x.c_str()); puts(""); }
  return 0;
}
int main(int c,char**v){ prctl(PR_SET_DUMPABLE,0); /* 落ちても 8GB のダンプを C: に作らない（WSL は ulimit -c 0 が効かない） */ AC=c;AV=v; pthread_attr_t a; pthread_attr_init(&a); pthread_attr_setstacksize(&a,(size_t)8<<30); pthread_t t; if(pthread_create(&t,&a,th,0)) die("thread"); pthread_join(t,0); return RET; }
