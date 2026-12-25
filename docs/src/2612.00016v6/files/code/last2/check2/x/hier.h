// 階層式の下限。状態から情報を落とした「簡単な状態」α では続け方が増えるだけなので、α の残り費用は S の残り費用の下限。
// α: 請求の部分集合だけ残し、方程式と P（帰りの上りまでの和）を忘れる。P の無い高さの払いは請求を立てない。
static int bcap=99; // これより大きい残りでは簡単な状態に聞かない
static int absm=0x7; // 1: 請求なし、2: 1つずつ、4: 2つずつ、8: 全部（P は忘れる）、16: P だけ残す、32: P と請求1つ
static int FM=getenv("FM")?atoi(getenv("FM")):0; // 1: 簡単な状態では、まだ窓の外と決まっていない下りの数も忘れる
static int value(St&A,int b); 
static void simplify1(St&A){ // 請求1つ・式なし: V の取りうる値を公約数の等差に広げる
  if(A.nq!=1)return; E&V=A.q[0].V; int g=0; bool p=false,m=false; for(int i=0;i<A.nv;i++)if(V.v[i]){g=__gcd(g,abs((int)V.v[i])); (V.v[i]>0?p:m)=true;} if(!g){A.nv=0;return;}
  for(int i=0;i<A.nv;i++)if(V.v[i])V.c+=V.v[i]*A.lb[i]; int c=V.c; if(p&&m){c%=g;if(c<0)c+=g;} V=K0(c); A.nv=0; if(p){V.v[A.nv]=g;A.lb[A.nv]=0;A.ub[A.nv++]=INF;} if(m){V.v[A.nv]=-g;A.lb[A.nv]=0;A.ub[A.nv++]=INF;} }
static bool byabs(const St&S,int b){ if(b>bcap)return false; int nq=S.nq; bool anyP=false; for(int h=LO+2;h<=Y+1;h++)anyP|=S.pv[h+OF];
  // nolem: 補題 S の検査は簡単な状態ではしない（検査は続け方を消すだけなので、外すのは緩める側）
  auto tryA=[&](unsigned mask,bool kp,bool ke,int id)->bool{ St A=S; int m=0; for(int i=0;i<nq;i++)if(mask>>i&1)A.q[m++]=S.q[i]; A.nq=m; if(!ke)A.ne=0; if(!kp)for(int i=0;i<NH;i++){A.pv[i]=false;A.ni[i]=0;A.iok[i]=false; if(!(A.found>>i&1))A.wa[i]=0;} A.nolem=true; if(FM)for(int h=LO+1;h<Y;h++){int i=h+OF; if(Q[i-1]){A.pr[i]+=3*(A.U[i]-A.Up[i]);A.Up[i]=A.U[i];A.mm[i]=A.pr[i];}} if(m==1&&!kp)simplify1(A); if(value(A,b)>=b){cutabs[id]++;return true;} return false; };
  if((absm&1)&&(nq||anyP)&&tryA(0,false,false,0))return true;
  if((absm&2)&&(nq>1||anyP))for(int i=0;i<nq;i++)if(tryA(1u<<i,false,false,1))return true;
  if((absm&16)&&nq&&anyP&&tryA(0,true,false,4))return true;
  if((absm&32)&&nq>1&&anyP)for(int i=0;i<nq;i++)if(tryA(1u<<i,true,false,5))return true;
  if((absm&4)&&(nq>2||(anyP&&nq==2)))for(int i=0;i<nq;i++)for(int j=0;j<i;j++)if(tryA(1u<<i|1u<<j,false,false,2))return true;
  if((absm&8)&&nq>2&&anyP&&tryA((1u<<nq)-1,false,true,3))return true;
  return false; }
// 鍵の検査（AUD=1 で直した省き方、AUD=2 でわざと誤らせた省き方）: 探索は省かない鍵で行い、省いた鍵が同じ状態どうしで残り費用の範囲が食い違わないかを見る
#include <unordered_map>
static int AUD=getenv("AUD")?atoi(getenv("AUD")):0; struct AR{uint64_t b,full;int lo,hi;}; static unordered_map<uint64_t,AR> AT; static long long audn=0,audm=0,audbad=0;
static void audit(const St&A,uint64_t fa,int lo,int hi){ uint64_t a,b; KF=AUD==1?0:AUD; keyof(A,a,b); KF=1; auto it=AT.find(a^b*31); audn++; if(it==AT.end()){AT[a^b*31]={b,fa,lo,hi};return;} AR&r=it->second; if(r.full!=fa)audm++; if(lo>r.hi||r.lo>hi){audbad++;return;} r.lo=max(r.lo,lo);r.hi=min(r.hi,hi); }
static int value(St&A,int b){ // A の残り費用（b で頭打ち）
  canon(A); if(AUD)KF=1; uint64_t ka,kb; keyof(A,ka,kb); ka^=0x5555; Ent*e=look(ka,kb); if((int)e->lb>=b)return (int)e->lb; if((int)e->ub<b)return (int)e->ub; nval++; const int lb0=e->lb;
  int K0_=K,hc=hitcost; bool G0=G; G=false; depthv++; int base=cost(A),r=b;
  for(int k=lb0+1;k<=b;k++){ K=base+k; hit=false; St T=A; nsearch++; go(T); if(hit){ r=hitcost-base; hit=false; break; } e=look(ka,kb); if((int)e->lb<k)e->lb=k; }
  if(r<b){ e=look(ka,kb); if((int)e->ub>r)e->ub=r; } K=K0_; if(AUD)audit(A,ka,r,r<b?r:255);hitcost=hc;G=G0;depthv--; return r; }
static void go(St&S){ if(hit)return; nodes++; settle(S); int co=cost(S),b=K-co; if(G)for(int h=LO;h<Y;h++)if(LB(S,h)>gct[h+OF])GF("高さごとの下限"); if(b<=0)GF("費用"); if(dead(S))GF("請求");
  bool done=S.nq==0&&(S.found&needT)==needT;
  if(done&&!S.nolem&&lemS(S)){sk++;GF("補題S");}
  if(done&&!G){ hit=true;hitcost=co; if(!depthv){strcpy(best,trs); char*p=best+strlen(best); p+=sprintf(p," | 高さごと"); for(int h=LO;h<Y;h++)p+=sprintf(p," %d",LB(S,h)); for(int e=0;e<S.ne;e++){p+=sprintf(p," | %d",S.eq[e].c);for(int i=0;i<S.nv;i++)if(S.eq[e].v[i])p+=sprintf(p,"%+dz%d",S.eq[e].v[i],i);} } return; }
  if(!canon(S))GF("束ね");
  if(G){ gst++; if(S.t==0){gend=done; if(!done)gwhy="語の始まり"; return;}
    for(int i=0;i<S.nv;i++)if(S.val[i]<S.lb[i]||S.val[i]>S.ub[i])GF("束ねた変数の範囲"); for(int e=0;e<S.ne;e++)if(ev(S,S.eq[e]))GF("束ねた式");
    if(done){ expand(S); return; } if(pruned(S))GF("請求の束"); if(byabs(S,b))GF("簡単な状態"); expand(S); return; }
  uint64_t ka,kb; keyof(S,ka,kb); if(S.nolem)ka^=0x5555; Ent*e=look(ka,kb); if((int)e->lb>=b){hits++;return;} if(depthv&&(int)e->ub<b){hit=true;hitcost=co+(int)e->ub;hits++;return;}
  if(pruned(S)){cutch++;e=look(ka,kb);if((int)e->lb<b)e->lb=b;return;}
  if(byabs(S,b)){e=look(ka,kb);if((int)e->lb<b)e->lb=b;return;}
  expand(S); e=look(ka,kb); if(!hit){if((int)e->lb<b)e->lb=b;} else if(hitcost-co<(int)e->ub)e->ub=hitcost-co; }
