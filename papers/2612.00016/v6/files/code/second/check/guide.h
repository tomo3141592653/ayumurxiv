// 語の払いを定義（論文 §2）から計算し、探索にその語だけをなぞらせる。K = 本当の和 + 1 で道が残らなければ誤り
#include <fstream>
#include <iostream>
#include <map>
struct Word{ vector<int> u; vector<int> A,B; map<int,int> d2; map<int,bool> t2; map<int,int> cc; };
extern bool tabCheck; extern unsigned tQm; extern bool tQlow; extern int tOrder;
static Word analyse(const string&w){
  Word W; int n=w.size(); W.u.assign(n+1,0); for(int i=0;i<n;i++) W.u[i+1]=W.u[i]+(w[i]=='+'?1:-1);
  W.A.assign(n,0); W.B.assign(n,0);
  for(int t=0;t<n;t++) if(w[t]=='+'){ int q=W.u[t]; long S=0; int smin=-1; for(int s=t-1;s>=0;s--){ S+=W.u[s]-(q-1); if(W.u[s]==q-1&&S==-1) smin=s; }
    if(smin<0) continue; int c=-1; for(int s=t-1;s>=0;s--) if(w[s]=='-'&&W.u[s]==q+1){c=s;break;}
    if(c>=0){ W.A[c]++; continue; } for(int s=smin;s<t;s++) if(w[s]=='-'&&W.u[s]==q-1){c=s;break;} if(c<0) die("B の相手が無い"); W.B[c]++; }
  for(int t=0;t<n;t++) if(w[t]=='-'){ int k=W.A[t]+W.B[t]; W.cc[W.u[t]]+=k==0?4:k==1?1:0; if(k>2) die("3回払い"); if(k==2){ if(W.d2.count(W.u[t])) die("D2 が2つ"); W.d2[W.u[t]]=t; W.t2[W.u[t]]=!(t+1<n&&w[t+1]=='+'); } }
  return W; }
static long nw,np,bad,o2,nrel; static map<string,int> qs; static int minsum=999;
static void guideWord(const string&w){
  nw++; Word W=analyse(w); auto T1=[&](int h){return W.d2.count(h)&&!W.t2[h];}; auto T2=[&](int h){return W.d2.count(h)&&W.t2[h];};
  auto cp_=[&](int h){ return (W.cc.count(h)?W.cc[h]:0)-(T2(h-1)?2:0); };
  static int kinds0=useKinds, relmax=getenv("RELMAX")?atoi(getenv("RELMAX")):11;
  for(auto&pr:W.d2){ int x=pr.first; bool ok=true; for(int h=0;h<=Y&&ok;h++){ if((REQm>>h&1)&&!T1(x+h+LO)) ok=false; if((FORBm>>h&1)&&T1(x+h+LO)) ok=false; } if(!ok) continue;
    Qm=0; Qlow=T2(x+LO-1); for(int h=0;h<=Y-2;h++) if(T2(x+LO+h)) Qm|=1u<<h;
    int sum=0; for(int h=0;h<Y;h++) sum+=trueC[h]=cp_(x+LO+h);
    G.h.assign(W.u.size(),0); G.ch.assign(W.u.size(),'n'); for(size_t i=0;i<W.u.size();i++){ G.h[i]=W.u[i]-x-LO; if(i<W.A.size()) G.ch[i]=W.A[i]?(W.B[i]?'d':'a'):(W.B[i]?'b':'n'); }
    int dy=W.d2[x+LO+Y],d1=W.d2[x+LO+Y-1]; gFst=-1; for(size_t i=0;i<G.h.size();i++) if(G.h[i]==Y+1){gFst=i;break;}
    int o=d1<dy?1:2; if(tabCheck&&(Qm!=tQm||Qlow!=tQlow||o!=tOrder)){ Qm=tQm; Qlow=tQlow; continue; } K=sum+1; np++; if(o==2) o2++; minsum=min(minsum,sum);
    // 忘れた状態の表は Q だけで決まるので、Q が変わった時だけ消す。和の大きい語は忘れる枝切りなしで追う（別に数える）
    static unsigned lastQ=~0u; unsigned qq=Qm*2+Qlow; useKinds=sum<=relmax?kinds0:0; if(useKinds){ nrel++; if(qq!=lastQ){ memset(T,0,(Tmask+1)*16); lastQ=qq; } }
    string q; for(int h=0;h<Y;h++) if(Qm>>h&1) q+=to_string(h+LO)+","; if(Qlow) q=to_string(LO-1)+","+q; qs[q+"/"+to_string(o)]++;
    if(!runOrder(o,K,true,max(dy,d1))){ bad++; if(bad<=3) printf("切れた: x=%d Q=%s 順%d 和=%d f=%d dy=%d d1=%d 語 %s\n",x,q.c_str(),o,sum,gFst,dy,d1,w.c_str()); }
  } }
// ファイルの語をなぞる。secs>0 なら、語を少しずつ変えたものも時間いっぱいなぞる
static int runGuide(const char*file,int secs,unsigned seed){
  ifstream f(file); string line; vector<string> pool;
  while(getline(f,line)){ size_t p=line.find_last_not_of("+-"); string w=p==string::npos?line:line.substr(p+1); if(w.size()>=10) pool.push_back(w); }
  if(!secs) for(auto&w:pool) guideWord(w);
  else { srand(seed); time_t t=time(0); vector<string> live; for(auto&w:pool) if(w.size()<=160) live.push_back(w); 
    static long cov0[80]; const long RARE=getenv("RARE")?atol(getenv("RARE")):30; vector<string> fav; for(auto&w:pool) if(w.size()<=160) guideWord(w); memcpy(cov0,cov,sizeof cov);
    while(time(0)-t<secs&&live.size()){ size_t ix=rand()%live.size(); string w=live[ix]; if(fav.size()&&rand()%2){ w=fav[rand()%fav.size()]; } int m=1+rand()%4; for(int i=0;i<m;i++){ int p=rand()%w.size(); switch(rand()%5){ case 0: w[p]=w[p]=='+'?'-':'+';break; case 1: w.insert(p,rand()%2?"+-":"-+");break; case 2: if(w.size()>14&&p+2<=(int)w.size()) w.erase(p,2);break; case 3: {int q=rand()%w.size(); swap(w[p],w[q]);break;} default: {int l=2+rand()%8; if(p+l<=(int)w.size()) w.insert(p,w.substr(p,l));} } }
      if(w.size()>200) continue; size_t before=qs.size(); long n0=np; guideWord(w); bool rare=false; for(int i=0;i<80;i++) if(cov[i]>cov0[i]&&cov0[i]<RARE){ rare=true; if(cov0[i]==0&&getenv("SHOW")) printf("初めて [%d] %s: %s\n",i,covn[i],w.c_str()); } memcpy(cov0,cov,sizeof cov);
      if(rare) for(int z=0;z<8;z++) fav.push_back(w);
      if(np>n0&&(qs.size()>before||rare||rand()%20==0)){ if(live.size()<20000) live.push_back(w); else live[ix]=w; } } }
  for(int i=0;i<80;i++) if(covn[i]) printf("  [%2d] %-50s %ld\n",i,covn[i],cov[i]);
  printf("なぞり: 語 %ld 位置 %ld（順2 %ld、忘れる枝切りあり %ld） 切れた %ld (Q,順)の種類 %zu 最小の和 %d 節点 %lu 外した 請求%lu 式%lu 候補%lu 窓 %lu\n",nw,np,o2,nrel,bad,qs.size(),minsum,nodes,dropReq,dropEq,dropCand,twCut); return bad?1:0; }
