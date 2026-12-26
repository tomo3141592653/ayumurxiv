// Independent re-implementation of the backward search of b2/proof.md (written from the definitions;
// back/back.cpp and back/guide.py were not read).
// Heights are indexed from LO=x-5: idx 0 = LO, X=5 = x, Y=5+g = y. Deep = idx <= -1.
// usage: indep search g K "q1,q2,.." six [maxnodes] [show]   Q relative to x; six = in | out | both
//          in  : literal bound of proof.md for c'(x-5)  (x-6 in T_2)
//          out : x-6 not in T_2
//          both: bound valid in the two cases
//        indep check corpus nrandom six      soundness check of the pruning along real words
#include <cstdio>
#include <cstddef>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <random>
#include <algorithm>
#include <climits>
#include <ctime>
using namespace std;
typedef __int128 LL;
#ifdef BIG
const int MV=120, MR=40, ME=60, MH=12;
#else
const int MV=30, MR=30, ME=40, MH=12;
#endif
struct Form{ int c; int a[MV]; };
static inline void fz(Form&f){ memset(&f,0,sizeof f); }
static inline void addm(Form&f,const Form&g,int k){ f.c+=k*g.c; for(int i=0;i<MV;i++) f.a[i]+=k*g.a[i]; }
struct Req{ int L; char B; Form base; };           // V_s = U_s - L N_s - base
struct St{
  int u,H,nv,nr,ne,tt; Form N,U;
  int c[MH],m[MH],m0[MH],p[MH]; char bs[MH];       // bs: 0 none, 1 B only, 2 both
  int lastUp[MH];
  Req r[MR]; Form e[ME];
  St(){} St(const St&o){ *this=o; }
  St&operator=(const St&o){ memcpy((void*)this,(const void*)&o,offsetof(St,r)); memcpy((void*)r,(const void*)o.r,o.nr*sizeof(Req)); memcpy((void*)e,(const void*)o.e,o.ne*sizeof(Form)); return *this; }
};
struct Ent{ int h; Form N,U; int dv; }; // dv: for a down from LO, -1 = single-time block after it, else index of the block's variables
static vector<Ent> path; static vector<string> desc;
int g,K,Y; const int X=5; bool inQ[MH]; bool L1=false, noD2=false, noPend=false; int PM=-1; int sixmode; bool useGo=true;
long long nodes,maxnodes,surv,cutw,cutc,cutr,cute,cutg,cutd; int show; bool aborted;
// ---- guide (real word)
long long npart=0; bool G=false; vector<int> W; vector<int> ch; int off; vector<int> val; bool okGuide; string failwhy; bool ended;
int evalf(const Form&f){ long long s=f.c; for(int i=0;i<(int)val.size();i++) s+=(long long)f.a[i]*val[i]; return (int)s; }

// ---- LP feasibility: exists v>=0 with all equations =0 (exact; overflow => feasible)
bool feasible(const St&s){
  int m=s.ne,n=s.nv; if(!m) return true;
  static LL T[ME][MV+1]; int bas[ME];
  for(int i=0;i<m;i++){
    const Form&f=s.e[i]; int gg=0; bool pos=false,neg=false;
    for(int j=0;j<n;j++){ gg=__gcd(gg,abs(f.a[j])); if(f.a[j]>0)pos=true; if(f.a[j]<0)neg=true; }
    if(!gg){ if(f.c) return false; } else if(f.c%gg) return false;
    if(f.c>0&&!neg) return false; if(f.c<0&&!pos) return false;
    int sg=(-f.c>=0)?1:-1;
    for(int j=0;j<n;j++) T[i][j]=sg*f.a[j]; T[i][n]=sg*(-f.c); bas[i]=n+1+i;
  }
  LL D=1; const LL LIM=((LL)1)<<60;
  for(int it=0;it<2000;it++){
    int col=-1;
    for(int j=0;j<n&&col<0;j++){ LL z=0; for(int i=0;i<m;i++) if(bas[i]>n) z+=T[i][j]; if(z>0) col=j; }
    if(col<0){ for(int i=0;i<m;i++) if(bas[i]>n&&T[i][n]!=0) return false; return true; }
    int row=-1;
    for(int i=0;i<m;i++) if(T[i][col]>0){
      if(row<0) row=i; else { LL l=T[i][n]*T[row][col], r=T[row][n]*T[i][col]; if(l<r||(l==r&&bas[i]<bas[row])) row=i; } }
    if(row<0) return true; // cannot happen
    LL p=T[row][col];
    for(int i=0;i<m;i++) if(i!=row){ LL q=T[i][col];
      for(int j=0;j<=n;j++){ T[i][j]=(T[i][j]*p-q*T[row][j])/D; if(T[i][j]>LIM||T[i][j]<-LIM) return true; } }
    D=p; bas[row]=col;
  }
  return true;
}
// ---- cost
// heights whose D_2-down lies before d_y by hypothesis (x-6 aside)
static inline bool need(int h){ return inQ[h]||(g>=2&&(h==X||(L1&&h==X-1))); }
int bnd(const St&s,int h){
  bool q = h==0 ? sixmode!=1 : inQ[h-1];
  if(!q) return s.c[h];
  bool d0 = s.bs[h]==1 || (h<Y-1 && !inQ[h] && ((g>=2&&h==X-1&&!L1)||(h>X)));
  int t=(PM>h?s.m[h]:s.p[h])+3*s.m0[h]+(d0?1:0);
  if(h==0&&sixmode==2) t=min(t,s.c[h]);
  return max(s.c[h]-2,t);
}
int slack(const St&s,int h,int b){
  bool q = h==0 ? sixmode!=1 : inQ[h-1];
  bool may = s.bs[h]==0 && s.H>=h && (inQ[h] || h==X || h<X-1 || (h==X-1&&(g==0||L1)));
  return b-s.c[h]+(q?2:0)+(may?1:0);
}
// ---- cost to go: least number of downs from heights in Z on a path prepended at u, below H, ending at L, with sum G
const int R=48; struct Tab{ unsigned char f[MH][2*R+1], lo[MH][2*R+2], hi[MH][2*R+2]; };
map<int,Tab*> tabs;
Tab* table(int Z,int H,int L){
  int key=((Y*512+Z)*16+H)*16+L; auto it=tabs.find(key); if(it!=tabs.end()) return it->second;
  Tab*t=new Tab; memset(t,60,sizeof(Tab));
  auto &f=t->f;
  auto calc=[&](){ for(int u=0;u<Y;u++){ t->hi[u][2*R+1]=60; for(int i=2*R;i>=0;i--) t->hi[u][i]=min(t->hi[u][i+1],f[u][i]); // min over G>=i
      int cur=60; for(int i=0;i<=2*R;i++){ cur=min(cur,(int)f[u][i]); t->lo[u][i]=cur; } } };
  calc(); bool ch=true;
  // remaining need x (index x+R), end buckets are lumps
  auto after=[&](int u,int i,int d)->int{ // value after spending a contribution d
    int j=i-d; bool top=(i==2*R),bot=(i==0);
    if(j>2*R)j=2*R; if(j<0)j=0;
    if(top) return t->hi[u][min(j,2*R)]; if(bot) return t->lo[u][max(j,0)];
    return f[u][j]; };
  auto goal=[&](int u,int i,int d){ if(u!=L) return false; int j=i-d-R; if(i==2*R) return j<=0; if(i==0) return j>=0; return j==0; };
  while(ch){ ch=false;
    for(int u=0;u<Y;u++) for(int i=0;i<=2*R;i++){
      int b=f[u][i];
      auto tr=[&](int v,int d,int cost){ int x=goal(v,i,d)?0:after(v,i,d); b=min(b,x+cost); };
      if(u>0) tr(u-1,u-1-L,0);
      if(u+1<=min(H,Y-2)) tr(u+1,u+1-L,(Z>>(u+1))&1);
      if(u==0){ int cs=Z&1; tr(0,-1-2*L,cs); // j=0: times -1 and 0: (-1-L)+(-L)
        // j>=1: any amount <= 3(-1-L)-1-L ; need grows to anything >= i+...
        int j=i-(3*(-1-L)-1-L); if(i==0) j=0; if(j>2*R) j=2*R; if(j<0) j=0;
        int x=t->hi[0][j]; if(L==0){ if(R>=j||i==0) x=0; } b=min(b,x+cs); }
      if(u==Y-2&&H>=Y-1){ int cs=(Z>>(Y-1))&1; tr(Y-1,Y-1-L,cs);
        if(H>=Y){ int j=i-(2*(Y-1-L)+(Y-L)); if(i==2*R) j=2*R; if(j<0) j=0; b=min(b,t->lo[Y-1][j]+cs); } }
      if(b<f[u][i]){ f[u][i]=b; ch=true; }
    }
    if(ch) calc();
  }
  return tabs[key]=t;
}
void range(const Form&V,int nv,bool&lof,int&lo,bool&hif,int&hi){ lof=hif=true; lo=hi=V.c; for(int i=0;i<nv;i++){ if(V.a[i]>0)hif=false; if(V.a[i]<0)lof=false; } }
Form Vof(const St&s,const Req&r){ Form v=s.U; addm(v,s.N,-r.L); addm(v,r.base,-1); return v; }

bool dead(const St&s,int&why){
  // PM = highest level the word must still visit before t (open requests, unread required D_2-downs)
  PM=-1; if(!noPend){ for(int i=0;i<s.nr;i++) PM=max(PM,s.r[i].L); for(int h=0;h<Y;h++) if(need(h)&&s.bs[h]!=2) PM=max(PM,h); }
  int b[MH],s1=0,s2=0; for(int h=0;h<Y;h++){ b[h]=bnd(s,h); if(h<X) s1+=b[h]; else s2+=b[h]; }
  int cost = g>=2? max(3,s1)+s2 : s1+s2;
  if(cost>=K){ why=1; return true; }
  for(int h=0;h<Y;h++) if(need(h)&&s.bs[h]!=2&&s.H<h){ why=2; return true; }
  for(int i=0;i<s.nr;i++){ const Req&r=s.r[i]; if(r.L>s.H){ why=2; return true; }
    Form V=Vof(s,r); bool lf,hf; int lo,hi; range(V,s.nv,lf,lo,hf,hi);
    if(r.L==s.H&&hf&&hi<0){ why=2; return true; }
    if(r.B&&lf&&lo>0){ why=2; return true; }
  }
  if(!useGo) return false;
  int sl[MH],ord[MH]; for(int h=0;h<Y;h++){ sl[h]=slack(s,h,b[h]); ord[h]=h; }
  sort(ord,ord+Y,[&](int a,int c){ return sl[a]<sl[c]; });
  int Hc=min(s.H,Y+1);
  // least number of Z-downs on a path prepended at height u, staying <= H, ending at L, V + sum = 0
  auto path1=[&](int Z,int H,int L,int u,const Form&V){ Tab*t=table(Z,H,L); bool lf,hf; int lo,hi; range(V,s.nv,lf,lo,hf,hi);
      auto cl=[&](int x){ return max(0,min(2*R,x+R)); };
      if(lf&&hf) return (int)t->f[u][cl(-lo)];
      if(hf) return (int)t->hi[u][cl(-hi)];
      if(lf) return (int)t->lo[u][cl(-lo)];
      return (int)t->hi[u][0]; };
  auto tryall=[&](auto&&q){
    int Z=0,sum=0; for(int k=0;k<Y;k++){ Z|=1<<ord[k]; sum+=sl[ord[k]]; if(sum>40) break;
      if(s1+s2+q(Z)-sum>=K) return true; }
    if(g>=2&&s1<3){ Z=0; sum=0; for(int k=0;k<Y;k++) if(ord[k]>=X){ Z|=1<<ord[k]; sum+=sl[ord[k]]; if(3+s2+q(Z)-sum>=K) return true; } }
    return false; };
  for(int i=0;i<s.nr;i++){ const Req&r=s.r[i]; Form V=Vof(s,r);
    if(tryall([&](int Z){ return path1(Z,Hc,r.L,s.u,V); })){ why=4; return true; } }
  // required D_2-down of h not yet read: the witness of the record up into h+2 is at height h, before t
  if(!noD2) for(int h=0;h<=Y-2;h++) if(need(h)&&s.bs[h]!=2){
    bool c1 = s.u<=h+1, c2 = s.u>=h+2 || s.H>=h+2; Form V1,V2; fz(V2); V2.c=1;
    if(c1){ int r=s.lastUp[h+2]; V1=s.U; addm(V1,s.N,-h); addm(V1,path[r].U,-1); addm(V1,path[r].N,h); V1.c+=1; }  // sum over [t,r) + 1
    if(tryall([&](int Z){ int v=1000;
        if(c1) v=min(v,path1(Z,h+1,h,s.u,V1));
        if(c2){ int d=0; for(int k=s.u+1;k<=h+2;k++) d+=(Z>>k)&1; v=min(v,d+path1(Z,h+1,h,h+1,V2)); }
        return v; })){ why=5; return true; } }
  return false;
}
void expand(St&s);
// window of x-6, applied to survivors: true if no word with sum < K can have this state
bool windowCut(const St&s){
  int s1=0,s2=0,b[MH]; for(int h=0;h<Y;h++){ b[h]=bnd(s,h); if(h==0) continue; if(h<X) s1+=b[h]; else s2+=b[h]; }
  auto tot=[&](int c0){ return g>=2? max(3,s1+c0)+s2 : s1+c0+s2; };
  if(sixmode!=0 && tot(s.c[0])<K) return false;            // possible with x-6 not in T_2
  if(sixmode==1) return true;
  int rho=-1; while(tot(rho+1)<K && rho<1000) rho++;
  int p=s.p[0]+3*s.m0[0]; if(rho<p) return true;
  if(rho>p||s.c[0]-2>rho) return s.c[0]-2>rho;
  if(sixmode==0&&s.c[0]<=rho) return false;  // the test as written in proof.md
  if(!(s.m[0]+3*s.m0[0]>rho)) return false;
  int n=0,big=0,dv=0; for(int i=(int)path.size()-1;i>=0&&path[i].h!=1;i--) if(path[i].h==0&&i>0&&s.m[0]>0){ // every time at LO read before F is a down, or an up into F's height
      if(path[i-1].h==1) continue; n++; if(path[i].dv>=0){ big++; dv=path[i].dv; } }
  if(!n) return false; if(n>3||big>1) return true;
  if(!big) return false;
  St t=s; Form f; fz(f); f.c=-1; f.a[dv]=1; if(t.ne+2>ME) return false; t.e[t.ne++]=f; f.c=-2; f.a[dv]=0; f.a[dv+1]=1; t.e[t.ne++]=f;
  if(G) return !(val[dv]==1&&val[dv+1]==2);
  return !feasible(t);
}
void visit(St&s){ // s complete (closures done)
  if(aborted) return;
  nodes++; if(nodes>maxnodes){ aborted=true; return; }
  int why=0;
  if(dead(s,why)){ (why==1?cutc:why==2?cutr:why==4?cutg:cutd)++; if(G){ okGuide=false; failwhy= why==1?"cost":why==2?"request":why==4?"costtogo":"D2 to go"; } return; }
  if(!s.nr){ bool all=true; for(int h=0;h<Y;h++) if(need(h)&&s.bs[h]!=2) all=false;
    if(all&&windowCut(s)){ cutw++; if(G){okGuide=false;failwhy="window";} return; }
    if(all){ surv++; if(G){ okGuide=true; ended=true; return; }
      if(surv<=show){ printf("SURV cost:"); for(int h=0;h<Y;h++) printf(" %d:%d(c%d m%d)",h-5,bnd(s,h),s.c[h],s.m[h]); printf(" H=%d ne=%d\n   (time runs right to left) ",s.H-5,s.ne);
        for(auto&d:desc) printf("%s ",d.c_str()); printf("\n");
        for(int i=0;i<s.ne;i++){ printf("   eq %d",s.e[i].c); for(int j=0;j<s.nv;j++) if(s.e[i].a[j]) printf(" %+d*v%d",s.e[i].a[j],j); printf(" = 0\n"); } }
      return; } }
  if(G&&(ended||s.tt<=0)){ okGuide=false; failwhy="word start reached without survivor"; return; }
  expand(s);
}
void addeq(St&s,const Form&V){ if(s.ne>=ME){ fprintf(stderr,"too many eqs\n"); exit(1);} s.e[s.ne++]=V; }
// closures of requests at the current explicit time, from request index i
void closeAt(St&s,int i,bool neweq){
  for(;i<s.nr;){ if(s.r[i].L!=s.u){ i++; continue; }
    Form V=Vof(s,s.r[i]); bool var=false; for(int j=0;j<s.nv;j++) if(V.a[j]) var=true;
    if(!var){ if(V.c==0){ s.r[i]=s.r[--s.nr]; continue; } i++; continue; }
    if(!G||evalf(V)==0){ St t=s; t.r[i]=t.r[--t.nr]; addeq(t,V); closeAt(t,i,true); }
    if(G&&evalf(V)==0) return;
    i++; }
  if(neweq&&!feasible(s)){ cute++; if(G){okGuide=false; failwhy="equations";} return; }
  visit(s);
}
void addReq(St&s,int L,bool B,const Form&base){ if(s.nr>=MR){ fprintf(stderr,"too many reqs\n"); exit(1);} s.r[s.nr].L=L; s.r[s.nr].B=B; s.r[s.nr].base=base; s.nr++; }
// a down from h (time = last path entry, already in N,U) gets charge k (0 u,1 a,2 b,3 both). typeI = next step up
bool allowed(const St&s,int h,int k,bool typeI){
  if(k>=2){ if(s.bs[h]) return false;
    if(inQ[h]) return k==3&&!typeI;
    if((h==X||(L1&&h==X-1))&&g>=2) return k==3&&typeI;
    if(k==3) return typeI&&(h<X-1||(h==X-1&&g==0)); }
  return true;
}
void charge(St s,int h,int k,bool neweq){
  s.m[h]++; if(k==0){ s.m0[h]++; s.c[h]+=4; } else if(k<3) s.c[h]++;
  if(k>=2){ s.bs[h]=k==3?2:1; s.H=min(s.H,h+1);
    if(h<=Y-2){ int r=s.lastUp[h+2]; if(r<0){ fprintf(stderr,"no up\n"); exit(1);} Form b=path[r].U; addm(b,path[r].N,-h); b.c-=1; addReq(s,h,true,b); } }
  if((k&1)&&h-2>=0){ int r=s.lastUp[h],L=h-2; Form b=path[r].U; addm(b,path[r].N,-L); b.c-=1;
    vector<Form> cand; bool done=false;
    for(int i=r+1;i<(int)path.size();i++) if(path[i].h==L){ Form V=path[i].U; addm(V,path[i].N,-L); addm(V,b,-1);
      bool var=false; for(int j=0;j<MV;j++) if(V.a[j]) var=true;
      if(!var){ if(V.c==0) done=true; } else cand.push_back(V); }
    if(!done){
      for(auto&V:cand) if(!G||evalf(V)==0){ St t=s; addeq(t,V); closeAt(t,0,true); if(G) return; }
      addReq(s,L,false,b); } }
  closeAt(s,0,neweq);
}
static const char*CN="uabd";
int realk(int t){ return ch[t]; }
void expand(St&s){
  int u=s.u; bool canUp=true,canDn=true;
  for(int i=0;i<s.nr;i++) if(s.r[i].B){ if(u==s.r[i].L) canUp=false; else if(u==s.r[i].L+1) canDn=false; else { fprintf(stderr,"B request, bad height\n"); exit(1);} }
  int tt=s.tt; auto hh=[&](int t){ return W[t]-off; };
  if(canUp&&u>0&&(!G||hh(tt-1)==u-1)){ // up from u-1
    St t=s; t.u=u-1; t.tt=tt-1; t.N.c++; t.U.c+=u-1; for(int h=0;h<u-1;h++) t.p[h]=t.m[h];
    path.push_back({u-1,t.N,t.U,-1}); t.lastUp[u]=path.size()-1; desc.push_back(to_string(u-1-5));
    closeAt(t,0,false); path.pop_back(); desc.pop_back(); }
  if(u==Y-1) { if(G&&hh(tt-1)!=u-1){ okGuide=false; failwhy="block"; } return; }
  bool typeI = path.size()>=2 && path[path.size()-2].h==u+1; // the step after the time at u is an up
  if(canDn&&u+1<=min(s.H,Y-2)&&(!G||hh(tt-1)==u+1)){
    int h=u+1; St t=s; t.u=h; t.tt=tt-1; t.N.c++; t.U.c+=h; for(int i=0;i<h;i++) t.p[i]=t.m[i];
    path.push_back({h,t.N,t.U,-1});
    for(int k=0;k<4;k++) if(!G||realk(tt-1)==k){ if(!allowed(s,h,k,typeI)){ if(G){okGuide=false;failwhy="charge not allowed";} continue; }
      desc.push_back(to_string(h-5)+CN[k]); charge(t,h,k,false); desc.pop_back(); }
    path.pop_back(); }
  if(canUp&&u==0&&(!G||hh(tt-1)==-1)) for(int big=0;big<2;big++){
    St t=s; if(t.nv+2>MV){ fprintf(stderr,"too many vars\n"); exit(1);} size_t vs=val.size();
    if(G){ int a=tt-1; while(a>=0&&hh(a)<0) a--; if(a<0){ okGuide=false; failwhy="word start reached without survivor (deep)"; return; }
      int len=tt-1-a, j=(len-1)/2; if((j>0)!=(big==1)) continue; int b=0; for(int i=a+1;i<tt;i++) b+=-1-hh(i);
      if(big){ val.push_back(j-1); val.push_back(b-j); } t.tt=a; } 
    // j=1+v, b=j+w: times 3+2v, sum of heights -(3+2v) - (1+v+w)
    if(!big){ t.N.c+=1; t.U.c-=1; } else { int v=t.nv; t.nv+=2; t.N.c+=3; t.N.a[v]+=2; t.U.c-=4; t.U.a[v]-=3; t.U.a[v+1]-=1; }
    t.N.c+=1; t.u=0; path.push_back({0,t.N,t.U,big?t.nv-2:-1});
    for(int k=0;k<4;k++) if(!G||realk(t.tt)==k){ if(!allowed(s,0,k,!big)){ if(G){okGuide=false;failwhy="charge not allowed";} continue; }
      desc.push_back(big?"[deep v"+to_string(t.nv-2)+",v"+to_string(t.nv-1)+"]":"-6"); desc.push_back(string("-5")+CN[k]); charge(t,0,k,false); desc.pop_back(); desc.pop_back(); }
    path.pop_back(); val.resize(vs); }
  if(canDn&&u==Y-2&&s.H>=Y-1&&(!G||hh(tt-1)==Y-1)) for(int big=0;big<2;big++){
    if(big&&s.H<Y) continue; int h=Y-1; St t=s; if(t.nv+2>MV){ fprintf(stderr,"too many vars\n"); exit(1);} size_t vs=val.size(); bool sv=ended; int a=0;
    if(G){ a=tt-1; while(a>0&&hh(a-1)>=Y-1) a--; int da=0,db=0; for(int i=a;i<tt-1;i++){ if(hh(i)==Y&&hh(i+1)==Y-1) da++; if(hh(i)==Y+1) db++; if(hh(i)>Y+1){okGuide=false;failwhy="too high";return;} }
      if((da>0)!=(big==1)) continue; if(big){ val.push_back(da-1); val.push_back(db); if(db&&s.H<Y+1){ okGuide=false; failwhy="H"; return; } } if(hh(a)!=Y-1){ ended=true; npart++; } t.tt=a; }
    if(!big){ t.N.c+=1; t.U.c+=Y-1; } else { int v=t.nv; t.nv+=2; bool e=s.H>=Y+1; // a=1+v, b'=w : Y-1 (2+v), Y (1+v+w), Y+1 (w)
      t.N.c+=3; t.N.a[v]+=2; t.U.c+=2*(Y-1)+Y; t.U.a[v]+=2*Y-1; if(e){ t.N.a[v+1]+=2; t.U.a[v+1]+=2*Y+1; } }
    t.u=h; for(int i=0;i<h;i++) t.p[i]=t.m[i];
    path.push_back({h,t.N,t.U,-1}); 
    for(int k=0;k<4;k++) if(!G||realk(tt-1)==k){ if(!allowed(s,h,k,typeI)){ if(G){okGuide=false;failwhy="charge not allowed";} continue; }
      St z=t; if(big){ z.p[h]=z.m[h]+1; z.lastUp[Y]=path.size()-1; } // the last down of the block comes after a visit to Y
      if(k>=2) z.H=min(z.H,h+1);
      // for a B-charged last down the block itself (before that down) contains no visit to Y+1
      if(k>=2&&big&&s.H>=Y+1){ if(G&&val.back()!=0){ okGuide=false; failwhy="b' with B"; } int v=z.nv-1; z.N.a[v]=0; z.U.a[v]=0; path.back().N=z.N; path.back().U=z.U; } else { path.back().N=t.N; path.back().U=t.U; }
      desc.push_back(string(big?"[high v"+to_string(t.nv-2)+",v"+to_string(t.nv-1)+"]":"")+to_string(h-5)+CN[k]); charge(z,h,k,false); desc.pop_back(); }
    path.pop_back(); val.resize(vs); if(!G) ended=sv; }
}
void start(int dy){
  path.clear(); desc.clear(); val.clear(); ended=false; nodes=surv=cutw=cutc=cutr=cute=cutg=cutd=0; aborted=false;
  St s; memset((void*)&s,0,sizeof s); memset(s.lastUp,-1,sizeof s.lastUp); s.H=Y+1; s.nv=2; s.u=Y-1;
  // last block: a downs from Y, b' from Y+1, then d_y at Y : Y-1 (a+1), Y (a+b'+1), Y+1 (b')
  s.N.c=2; s.N.a[0]=2; s.N.a[1]=2; s.U.c=2*Y-1; s.U.a[0]=2*Y-1; s.U.a[1]=2*Y+1;
  if(G){ int a=dy; while(a>0&&W[a-1]-off>=Y-1) a--; int da=0,db=0; for(int i=a;i<dy;i++){ int h=W[i]-off; if(h==Y&&W[i+1]-off==Y-1) da++; if(h==Y+1) db++; }
    val={da,db}; s.tt=a; }
  Form b; fz(b); b.c=-1; addReq(s,Y-2,false,b);
  path.push_back({Y-1,s.N,s.U,-1}); s.lastUp[Y]=0; desc.push_back(to_string(g)+"d [last v0,v1]");
  closeAt(s,0,false);
}
// ---- real words
struct Info{ vector<int> cnt; map<int,int> T1,T2,c; };
void analyse(const string&w,Info&I){
  int n=w.size(); W.assign(n+1,0); for(int i=0;i<n;i++) W[i+1]=W[i]+(w[i]=='+'?1:-1);
  vector<long long> P(n+2,0); for(int i=0;i<=n;i++) P[i+1]=P[i]+W[i];
  ch.assign(n+1,0);
  for(int t=0;t<n;t++) if(w[t]=='+'){ int q=W[t],s=-1; for(int i=0;i<t;i++) if(W[i]==q-1&&P[t]-P[i]-(long long)(q-1)*(t-i)==-1){ s=i; break; }
    if(s<0) continue; int d=-1; for(int i=t-1;i>=0;i--) if(w[i]=='-'&&W[i]==q+1){ d=i; break; }
    if(d>=0) ch[d]|=1; else { for(int i=s;i<t;i++) if(w[i]=='-'&&W[i]==q-1){ d=i; break; } if(d<0){ printf("no B target\n"); exit(1);} ch[d]|=2; } }
  I.T1.clear(); I.T2.clear(); I.c.clear();
  for(int t=0;t<n;t++) if(w[t]=='-'){ int k=ch[t]; I.c[W[t]]+= k==0?4:k==3?0:1; if(k==3) (w[t+1]=='+'?I.T1:I.T2)[W[t]]=t; }
}
long long nsend[5],nbad[5],nq6out; map<string,long long> whys; map<int,int> minv[5]; int shown=0;
void testword(string w){
  int u=0,mx=0; for(char c:w){ u+=c=='+'?1:-1; mx=max(mx,u); } while(u<mx+12){ w+='+'; u++; }
  Info I; analyse(w,I);
  auto cp=[&](int h){ auto it=I.c.find(h); int c= it==I.c.end()?0:it->second; return c-(I.T2.count(h-1)?2:0); };
  for(auto&e:I.T1){ int x=e.first; for(g=0;g<=4;g++){ if(g==1) continue; if(!I.T1.count(x+g)) continue; bool ok=true; for(int i=1;i<g;i++) if(I.T1.count(x+i)) ok=false; if(g>=2&&(I.T1.count(x-1)>0)!=L1) ok=false; if(g==0&&L1) ok=false; if(!ok) continue;
      Y=5+g; int y=x+g,dy=I.T1[y]; int tot=0; for(int h=x-5;h<y;h++) tot+=cp(h);
      memset(inQ,0,sizeof inQ); for(int h=0;h<Y;h++) if(I.T2.count(x-5+h)&&!(h==Y-1&&I.T2[x-5+h]>dy)) inQ[h]=true;
      bool six=I.T2.count(x-6); int save=sixmode; if(sixmode==1&&six) continue; if(sixmode==3) sixmode=six?0:1;
      if(!six) nq6out++;
      off=x-5; K=tot+1; G=true; okGuide=true; failwhy=""; maxnodes=1e9; start(dy); sixmode=save;
      nsend[g]++; int mn=0; if(!minv[g].count(0)||minv[g][0]>tot) minv[g][0]=tot; (void)mn;
      if(!okGuide||surv!=1){ nbad[g]++; whys[failwhy+(six?" [x-6 in T2]":" [x-6 not in T2]")]++;
        if(shown<show){ shown++; printf("BAD g=%d x=%d why=%s six=%d sum=%d ch: ",g,x,failwhy.c_str(),six,tot); for(int h=x-5;h<y;h++) printf("%d ",cp(h)); printf("\n  w=%s\n",w.c_str()); } }
  } }
  G=false;
}
int main(int argc,char**argv){
  string mode=argv[1]; L1=getenv("L1"); noD2=getenv("NOD2"); noPend=getenv("NOPEND");
  auto six=[&](string s){ sixmode= s=="in"?0: s=="out"?1: s=="auto"?3:2; };
  if(mode=="search"){ g=atoi(argv[2]); K=atoi(argv[3]); Y=5+g; string q=argv[4]; six(argv[5]); maxnodes=argc>6?atof(argv[6]):1e18; show=argc>7?atoi(argv[7]):0; if(getenv("NOGO")) useGo=false;
    for(size_t i=0;i<q.size();){ size_t j=q.find(',',i); if(j==string::npos) j=q.size(); int v=atoi(q.substr(i,j-i).c_str()); if(q!="none"&&v>=-5){ if(v+5>=Y||(g>=2&&(v==0||(L1&&v==-1)))){ fprintf(stderr,"bad Q\n"); return 2; } inQ[v+5]=true; } i=j+1; }
    clock_t t0=clock(); start(0);
    printf("g=%d K=%d Q={%s} six=%s nodes=%lld surv=%lld (window %lld) cut cost/req/eq/go/d2=%lld/%lld/%lld/%lld/%lld %s %.1fs\n",g,K,q.c_str(),argv[5],nodes,surv,cutw,cutc,cutr,cute,cutg,cutd,aborted?"ABORTED":L1?"[x-1 in T1] done":"done",(double)(clock()-t0)/CLOCKS_PER_SEC);
  } else { show=5; six(argv[4]); if(getenv("NOGO")) useGo=false; char buf[100000]; FILE*f=fopen(argv[2],"r"); long long nw=0; while(f&&fscanf(f,"%99999s",buf)==1){ testword(buf); nw++; }
    mt19937 rng(12345); int nr=atoi(argv[3]); for(int i=0;i<nr;i++){ int n=20+rng()%200; double p=0.45+0.2*(rng()%1000)/1000.0; string w; for(int j=0;j<n;j++) w+=(rng()%100000<p*100000)?'+':'-'; testword(w); nw++; }
    printf("words=%lld (x-6 not in T2: %lld, word starts inside the block of d_{y-1}: %lld)\n",nw,nq6out,npart); for(g=0;g<5;g++) if(g!=1) printf("g=%d tested=%lld bad=%lld min sum=%d\n",g,nsend[g],nbad[g],nsend[g]?minv[g][0]:-1);
    for(auto&e:whys) printf("  %s : %lld\n",e.first.c_str(),e.second); }
}
