// なぞる検査: 本物の語の動きだけを許して indep1.cpp の探索を走らせる
#define CHECK
#include "indep1.cpp"
struct Word{vector<int> u; vector<char> ch; map<int,int> d2; map<int,int> typ; int n;};
static void analyze(const vector<int>&w,Word&R){ int n=w.size(); R.n=n;R.u.assign(n+1,0);for(int i=0;i<n;i++)R.u[i+1]=R.u[i]+w[i];
  vector<int> A(n,0),B(n,0);
  for(int t=0;t<n;t++)if(w[t]>0){int q=R.u[t];ll s=0;int smin=-1;for(int i=t-1;i>=0;i--){s+=R.u[i]-(q-1);if(R.u[i]==q-1&&s==-1)smin=i;}
    if(smin<0)continue; int d=-1;for(int i=t-1;i>=0;i--)if(w[i]<0&&R.u[i]==q+1){d=i;break;}
    if(d>=0)A[d]++; else {for(int i=smin;i<t;i++)if(w[i]<0&&R.u[i]==q-1){d=i;break;} if(d<0){puts("no down for B!");exit(3);} B[d]++;}}
  R.ch.assign(n+1,'.');R.d2.clear();R.typ.clear();
  for(int i=0;i<n;i++)if(w[i]<0){ if(A[i]>1||B[i]>1){puts("double");exit(3);} R.ch[i]=A[i]?(B[i]?'d':'a'):(B[i]?'b':'u'); if(R.ch[i]=='d'){R.d2[R.u[i]]=i;R.typ[R.u[i]]=(i+1<n&&w[i+1]>0)?1:2;}}
}
static map<string,ll> cntr; static map<int,ll> minSum; static ll fails=0;
static int sumc(const Word&w,int x,int upto,bool pre){int s=0;for(int i=0;i<=upto&&i<w.n;i++)if(w.u[i+1]<w.u[i]&&w.u[i]>=x-5&&w.u[i]<=x){char c=w.ch[i];s+=c=='u'?4:c=='d'?0:1;}
  for(int h=x-6;h<=x-1;h++){auto it=w.typ.find(h);if(it!=w.typ.end()&&it->second==2)s-=2;} return s;}
static void one(const Word&w,const vector<int>&word,char ord,int k,bool S3,int sq,int dx,int dy,const char*name){
  ORD=ord;K=k;useS=S3;sQ=sq;trDx=dx;trDy=dy;TR=true;stopFirst=false; run(); cntr[name]++;
  if(!trErr.empty()||!trReached){ if(fails++<5){printf("FAIL %s K=%d Q=%d S=%d s=%d: %s reached=%d\n  ",name,k,Q,S3,sq,trErr.c_str(),trReached);for(int a:word)putchar(a>0?'+':'-');printf(" x? dx=%d dy=%d\n",dx,dy);} }
}
static int checkWord(const vector<int>&word,bool pairOnly=false){ static Word w; analyze(word,w); int did=0; static vector<int> rel;
  for(auto&[x,ty]:w.typ){ if(ty!=1)continue; auto a=w.typ.find(x-1); if(a!=w.typ.end()&&a->second==1)continue; auto y=w.typ.find(x+1); bool pair=y!=w.typ.end()&&y->second==1; if(pairOnly&&!pair)continue;
    rel.resize(w.n+1);for(int i=0;i<=w.n;i++)rel[i]=w.u[i]-x; W=rel.data();CH=w.ch.data(); Q=0;for(int h=x-6;h<=x-1;h++){auto it=w.typ.find(h);if(it!=w.typ.end()&&it->second==2)Q|=1<<(h-x+6);}
    int dx=w.d2[x],dy=pair?w.d2[x+1]:-1; int full=sumc(w,x,w.n,false),pre=sumc(w,x,dx,true); bool q1=Q>>5&1; did++;
    if(!q1&&pre>full){puts("pre>full");exit(3);}
    one(w,word,'X',(q1?full:pre)+1,false,-1,dx,dy,q1?"X q1":"X pre"); one(w,word,'X',full+1,true,-1,dx,dy,"X S");
    if(q1&&w.d2[x-1]>dx)cntr["  X x-1∈Q d_{x-1}>d_x"]++; bool v1=false;for(int i=0;i<dx;i++)if(w.u[i]==x+1)v1=true; if(!v1){cntr["  X x+1 未訪問"]++; for(int i=0;i<dx;i++)if(w.u[i]==x-1&&w.u[i+1]<x-1&&(w.ch[i]=='b'||w.ch[i]=='d'))cntr["  X x+1 未訪問で x-1 に B"]++;}
    if(pair){ minSum[(dx<dy?0:1000)+full]++; if(dx<dy){ one(w,word,'M',full+1,true,-1,dx,dy,"M S"); one(w,word,'M',full+1,false,-1,dx,dy,"M"); if(!q1)one(w,word,'M',full+1,true,max(0,pre),dx,dy,"M S sQ");
        bool v2=false;for(int i=0;i<dy;i++)if(w.u[i]==x+2)v2=true; cntr[v2?"  M x+2 が d_y より前":"  M x+2 が d_y より後"]++; if(!v2){int n=0;while(w.u[n]!=x+2)n++; for(int q=dy+2;q<n-1;q++)if(w.u[q]==x&&w.u[q+1]<x){cntr["  M (3.3) n_x>=1"]++;break;}}
        if(v2&&w.u[dy-1]==x)cntr["  M x+2 前, d_y の直前 x"]++; if(q1)cntr["  M x-1∈Q"]++; }
      else { one(w,word,'R',full+1,true,-1,dx,dy,"R S"); one(w,word,'R',full+1,false,-1,dx,dy,"R"); if(q1)cntr["  R x-1∈Q"]++; } if(Q)cntr["  対 Q≠∅"]++; }
  } return did; }
int main(int ac,char**av_){ buildTables(); string mode=av_[1];
  if(mode=="all"){int n=atoi(av_[2]); for(int L=1;L<=n;L++)for(ll b=0;b<(1LL<<L);b++){vector<int> w(L);for(int i=0;i<L;i++)w[i]=(b>>i&1)?1:-1; checkWord(w);} }
  else { unsigned seed=atoi(av_[2]); double secs=atof(av_[3]); int fixOrd=ac>4?atoi(av_[4]):-1; mt19937 g(seed); auto rnd=[&](int n){return (int)(g()%(unsigned)n);}; clock_t t0=clock(); ll total=0;
    auto el=[&]{return (double)(clock()-t0)/CLOCKS_PER_SEC;};
    while(el()<secs){ // 目的: 0 X だけ, 1 R, 2 M で x+2 が後, 3 M で x+2 が先、と Q
      int len=20+rnd(60); vector<int> w(len); for(int&a:w)a=rnd(100)<55?1:-1; int ord=fixOrd>=0?fixOrd:rnd(4); int wq=rnd(3)?rnd(64):0; static Word R;
      auto near=[&](int up,int L){ // up の証人までの近さ
        ll s=0;int bst=99;for(int i=up-1;i>=0;i--){s+=R.u[i]-L;if(R.u[i]==L)bst=min<int>(bst,(int)llabs(s+1));}return bst;};
      auto score=[&](const vector<int>&v)->double{ analyze(v,R); int n=R.n; map<int,int> f;for(int i=0;i<=n;i++)f.emplace(R.u[i],i); double best=-60;
        for(auto&[x,fx]:f){ if(x<1||!f.count(x+2))continue; double s=0; int fx1=f[x+1],fx2=f[x+2]; bool tx=R.typ.count(x)&&R.typ[x]==1, ty=R.typ.count(x+1)&&R.typ[x+1]==1; bool tz=R.typ.count(x-1)&&R.typ[x-1]==1; if(tz)s-=6;
          auto part=[&](int h,bool ok,int lo,int hi){ if(ok)return 0.0; double b=1e9; int r=f[h+2]-1; ll sr=0; // i から r までの和
            vector<ll> pre(n+2,0); for(int i=0;i<=n;i++)pre[i+1]=pre[i]+R.u[i]-h;
            for(int i=lo;i<hi&&i+1<n;i++)if(R.u[i]==h&&v[i]<0&&v[i+1]>0){ int cb=1000; for(int s=i;;s-=2){cb=min<int>(cb,(int)llabs(pre[r]-pre[s]+1)); if(s<2||R.u[s-1]!=h+1||R.u[s-2]!=h)break;} double c=min(6.0,0.6*sqrt((double)cb))+min(6.0,0.6*sqrt((double)near(i+1,h-2))); b=min(b,c);} 
            return -4-min(b,14.0); };
          s+=part(x,tx,ord==1?fx1:fx,fx2); if(tx&&ord==1&&R.d2[x]<fx1)s-=6;
          if(ord){ if(!f.count(x+3))continue; s+=part(x+1,ty,fx1,ord==1||ord==2?(ord==1&&tx?min(fx2,max(fx1,R.d2[x])):fx2):f[x+3]); if(tx&&ty){ if(ord==1&&R.d2[x]<R.d2[x+1])s-=5; if(ord==2&&R.d2[x+1]>fx2)s-=5; if(ord==3&&R.d2[x+1]<fx2)s-=5; if(ord==2&&R.d2[x+1]<fx2&&wq%2){int c=0;for(int i=R.d2[x+1]+2;i<fx2;i++)if(R.u[i]<x)c=1;s+=2*c;}} }
          for(int h=x-6;h<x;h++)if(wq>>(h-x+6)&1){ if(R.typ.count(h)&&R.typ[h]==2){s+=2.5; if(h==x-1&&tx&&!ord&&R.d2[h]>R.d2[x])s+=2;} else if(f.count(h+2)&&f.count(h)){int c=near(f[h+2]-1,h);s-=min(1.0,0.05*c);} }
          if(tx)s-=0.05*sumc(R,x,n,false); best=max(best,s);} return best-0.01*n;};
      double cur=score(w); int iters=6000; for(int it=0;it<iters&&el()<secs;it++){ double T=1.2*(1-(double)it/iters)+0.05; vector<int> v=w; int op=rnd(8); int i=rnd(v.size()); 
        if(op==0)v[i]=-v[i]; else if(op==1){int j=rnd(v.size());swap(v[i],v[j]);} else if(op==2&&i+1<(int)v.size())swap(v[i],v[i+1]); else if(op==3&&v.size()>12)v.erase(v.begin()+i);
        else if(op==4&&v.size()<220)v.insert(v.begin()+i,rnd(2)?1:-1); else if(op==5&&v.size()<200){int a=rnd(2)?1:-1,k=1+rnd(4);for(int q=0;q<k;q++){v.insert(v.begin()+i,-a);v.insert(v.begin()+i,a);}}
        else if(op==6&&v.size()>30){int k=2*(1+rnd(4));if(i+k<=(int)v.size()){int s=0;for(int q=i;q<i+k;q++)s+=v[q];if(s==0)v.erase(v.begin()+i,v.begin()+i+k);}} else if(op==7&&v.size()<200){int a=rnd(2)?1:-1,k=1+rnd(4);v.insert(v.begin()+i,k,-a);v.insert(v.begin()+i,k,a);}
        double s=score(v); if(s>=cur||exp((s-cur)/T)*1000>rnd(1000)){bool same=v==w;w=v;cur=s; if(!same&&it>iters/5&&cur>-4){total++;checkWord(w);}} } checkWord(w);total++; }
    printf("words=%lld\n",total); }
  for(auto&[a,b]:cntr)printf("%-40s %lld\n",a.c_str(),b); printf("min pair sums:"); int c=0;for(auto&[a,b]:minSum){if(c++<6||a>=1000)if(a<1012)printf(" %d:%lld",a,b);} printf("\nFAILS=%lld\n",fails); return fails!=0; }
