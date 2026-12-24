// なぞる検査: 本物の語の動きだけを許して indep1.cpp の探索を走らせる
#define CHECK
#include "indep1_t.cpp"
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
static void ufail(const char*s){if(fails++<5)printf("UNIT FAIL %s\n",s);}
static void unit(const Word&w,int x){ // 表と (3.3) の主張をじかに確かめる。W, Q は設定ずみ
  int n=w.n; for(int h=-5;h<=-1;h++)if(inQ(h)){ int r=0;while(W[r]!=h+2)r++; r--; ll s=0;int sg=-1;for(int i=r-1;i>=0;i--){s+=W[i]-h;if(W[i]==h&&s==-1)sg=i;} int c[6]={0};for(int i=sg;i<r;i++)if(W[i+1]<W[i]&&W[i]>=-5&&W[i]<=0)c[W[i]+5]++; for(int Z=0;Z<64;Z++){int a=0;for(int i=0;i<6;i++)if(Z>>i&1)a+=c[i];if(a<WT[h+5][Z])ufail("WT");} cntr["  表 WT"]++; }
  static mt19937 g(5); for(int rep=0;rep<30;rep++){ int t=g()%n; if(W[t]<-5||W[t]>0||t<1||(W[t]==0&&W[t-1]!=-1))continue; /* 高さ x はブロックの先頭だけ */ int c[6]={0};ll G=0;int H=W[t]; int lim=t-(int)(g()%80); for(int s=t-1;s>=0&&s>=lim;s--){ if(W[s]>2)break; H=max(H,W[s]); if(W[s+1]<W[s]&&W[s]>=-5&&W[s]<=0)c[W[s]+5]++; if(W[s]>=-5&&W[s]<=-1){ int L=W[s];ll S=0;for(int i=s;i<t;i++)S+=W[i]-L; int gg=(int)max<ll>(-GM,min<ll>(GM,S)); for(int HH=max(H,-4);HH<=1||HH==max(H,-4);HH++){for(int Z=0;Z<64;Z++){int a=0;for(int i=0;i<6;i++)if(Z>>i&1)a+=c[i]; if(a<TB[min(HH,1)+4][L+5][W[t]+5][Z][gg+GM])ufail("TB");} if(HH>=1)break;} cntr["  表 TB"]++; } } }
  auto a=w.d2.find(x),b=w.d2.find(x+1); if(b!=w.d2.end()&&w.typ.at(x+1)==1&&a->second<b->second){int r=0;while(W[r]!=2)r++; if(b->second<r)for(int i=b->second+2;i<r-1;i++)if(W[i+1]<W[i]&&W[i]>=-5&&W[i]<=0){ if(w.ch[i]=='d'||w.ch[i]=='b')ufail("3.3 charge"); int q=0;while(W[q]!=W[i]+1)q++; if(q>=i)ufail("3.3 out"); cntr["  (3.3) の下り"]++; } }
}
static void winUnit(const Word&w){ // x-6 の窓の主張を、語のすべての Type II の高さ q と、すべての読み始め t で直に確かめる
  for(auto&[q,ty]:w.typ){ if(ty!=2)continue; int n=w.n,cp=-2; for(int i=0;i<n;i++)if(w.u[i]==q+1&&w.u[i+1]==q)cp+=w.ch[i]=='u'?4:w.ch[i]=='d'?0:1;
    if(cp<0){ufail("c'<0");continue;} int F=-1; int c=0,m=0,m0=0,p=0,nb=0,big=0,bad=0; int last=-1; // 右から読む
    for(int t=n-1;t>=0;t--){ if(w.u[t]>=q+2){ F=t; p=m; nb=0;big=0;bad=0; }
      if(w.u[t]==q+1){ if(w.u[t+1]==q){ if(last>=0&&F>=0){ int cnt=last-t-1,b=0; for(int z=t+1;z<last;z++)b+=q-w.u[z]; if(cnt>1){big++; if(!(cnt==5&&b==4))bad++;} nb++; } m++; c+=w.ch[t]=='u'?4:w.ch[t]=='d'?0:1; m0+=w.ch[t]=='u'; } last=t; }
      if(F<0||w.u[t]!=q+1||m-p<1)continue; int pp=p+3*m0; if(cp<pp){ufail("c'<p");continue;} if(cp==pp&&c>cp&&m+3*m0>cp){ cntr["  窓の主張 ρ=p"]++; if(m-p>=2)cntr["  窓の主張 ρ=p, n>=2"]++; if(big)cntr["  窓の主張 ρ=p, 谷を読んだ"]++; if(m-p>3||big>1||bad)ufail("window claim"); } } } }
static int checkWord(const vector<int>&word,bool pairOnly=false){ static Word w; analyze(word,w); winUnit(w); int did=0; static vector<int> rel;
  for(auto&[x,ty]:w.typ){ if(ty!=1)continue; auto a=w.typ.find(x-1); if(a!=w.typ.end()&&a->second==1)continue; auto y=w.typ.find(x+1); bool pair=y!=w.typ.end()&&y->second==1; if(pairOnly&&!pair)continue;
    rel.resize(w.n+1);for(int i=0;i<=w.n;i++)rel[i]=w.u[i]-x; W=rel.data();CH=w.ch.data(); Q=0;for(int h=x-6;h<=x-1;h++){auto it=w.typ.find(h);if(it!=w.typ.end()&&it->second==2)Q|=1<<(h-x+6);}
    unit(w,x);
    int dx=w.d2[x],dy=pair?w.d2[x+1]:-1; int full=sumc(w,x,w.n,false),pre=sumc(w,x,dx,true); bool q1=Q>>5&1; did++;
    if(!q1&&pre>full){puts("pre>full");exit(3);}
    one(w,word,'X',(q1?full:pre)+1,false,-1,dx,dy,q1?"X q1":"X pre"); one(w,word,'X',full+1,true,-1,dx,dy,"X S");
    if(q1&&w.d2[x-1]>dx)cntr["  X x-1∈Q d_{x-1}>d_x"]++; bool v1=false;for(int i=0;i<dx;i++)if(w.u[i]==x+1)v1=true; if(!v1){cntr["  X x+1 未訪問"]++; for(int i=0;i<dx;i++)if(w.u[i]==x-1&&w.u[i+1]<x-1&&(w.ch[i]=='b'||w.ch[i]=='d'))cntr["  X x+1 未訪問で x-1 に B"]++;}
    if(pair&&getenv("DUMP")){static int nd[2]={0,0};int r=dx<dy?0:1;if(nd[r]++%200==0){FILE*f=fopen(r?"seedR.txt":"seedM.txt","a");for(int a:word)fputc(a>0?'+':'-',f);fputc(10,f);fclose(f);}}
    if(pair){ minSum[(dx<dy?0:1000)+full]++; if(dx<dy){ one(w,word,'M',full+1,true,-1,dx,dy,"M S"); one(w,word,'M',full+1,false,-1,dx,dy,"M"); if(!q1)one(w,word,'M',full+1,true,max(0,pre),dx,dy,"M S sQ");
        bool v2=false;for(int i=0;i<dy;i++)if(w.u[i]==x+2)v2=true; cntr[v2?"  M x+2 が d_y より前":"  M x+2 が d_y より後"]++; if(!v2){int n=0;while(w.u[n]!=x+2)n++; for(int q=dy+2;q<n-1;q++)if(w.u[q]==x&&w.u[q+1]<x){cntr["  M (3.3) n_x>=1"]++; {int mm=0;for(int z=dy+2;z<n-1;z++)if(w.u[z]<x&&w.u[z]>=x-5&&w.u[z+1]<w.u[z])mm++; cntr["  M (3.3) n_x>=1, m="+to_string(min(mm,5))]++;} break;}}
        if(v2&&w.u[dy-1]==x)cntr["  M x+2 前, d_y の直前 x"]++; if(q1)cntr["  M x-1∈Q"]++; }
      else { int n=0;while(w.u[n]!=x+2)n++; if(dy>=0&&n>0){cntr["  R 語"]++; bool sep=false;for(int q=dy;q<dx;q++)if(w.u[q]<x)sep=true; if(sep)cntr["  R d_y が d_x より前のブロック"]++;} one(w,word,'R',full+1,true,-1,dx,dy,"R S"); one(w,word,'R',full+1,false,-1,dx,dy,"R"); if(Q)cntr["  R Q≠∅"]++; if(q1)cntr["  R x-1∈Q"]++; } if(Q)cntr["  対 Q≠∅"]++; }
  } return did; }
int main(int ac,char**av_){ buildTables(); string mode=av_[1];
  if(mode=="all"){int n=atoi(av_[2]); for(int L=1;L<=n;L++)for(ll b=0;b<(1LL<<L);b++){vector<int> w(L);for(int i=0;i<L;i++)w[i]=(b>>i&1)?1:-1; checkWord(w);} }
  else if(mode=="file"){FILE*f=fopen(av_[2],"r");char b[4096];while(fgets(b,4096,f)){vector<int>w;for(char*c=b;*c;c++)if(*c=='+')w.push_back(1);else if(*c=='-')w.push_back(-1);checkWord(w);}}
  else if(mode=="win"){ mt19937 g(atoi(av_[2])); double secs=atof(av_[3]); auto rnd=[&](int n){return (int)(g()%(unsigned)n);}; clock_t t0=clock(); static Word R; ll total=0; // きつい Type II の窓を持つ短い語
    while((double)(clock()-t0)/CLOCKS_PER_SEC<secs){ vector<int> w(rnd(14)); int u=0,mx=0; for(int&a:w){a=rnd(2)?1:-1;u+=a;mx=max(mx,u);} while(u<mx){w.push_back(1);u++;} w.push_back(1); int k=rnd(9); for(int z=0;z<k;z++){w.push_back(-1);w.push_back(1);} w.push_back(1);w.push_back(1); int pos=rnd(4);
      for(int z=0;z<=3;z++){ if(z==pos){w.push_back(-1);w.push_back(-1);w.push_back(1);w.push_back(1);} if(z<3){w.push_back(1);w.push_back(-1);} } w.push_back(1);w.push_back(1); int L=rnd(30); for(int z=0;z<L;z++)w.push_back(rnd(100)<50?1:-1); analyze(w,R); winUnit(R); total++; } printf("words=%lld\n",total); }
  else if(mode=="plant"){ // 種の語に Type II・(3.3) の寄り道・d_{x-1}>d_x を植える。引数: seed 秒 種ファイル...
    mt19937 g(atoi(av_[2])); double secs=atof(av_[3]); auto rnd=[&](int n){return (int)(g()%(unsigned)n);}; vector<vector<int>> seeds; for(int z=4;z<ac;z++){FILE*f=fopen(av_[z],"r");char b[4096];while(f&&fgets(b,4096,f)){vector<int>w;for(char*c=b;*c;c++)if(*c=='+')w.push_back(1);else if(*c=='-')w.push_back(-1);if(w.size())seeds.push_back(w);}if(f)fclose(f);}
    clock_t t0=clock(); static Word R; ll total=0; auto valley=[&](int d1){vector<int>v; int d=0; // 高さ q から始まり q に戻る谷。最初の2歩は下
        v={-1,-1}; d=2; int L=rnd(10)+d1; for(int i=0;i<L;i++){ if(d>1&&rnd(2)){v.push_back(1);d--;} else {v.push_back(-1);d++;} } while(d-->0)v.push_back(1); return v;};
    auto ins=[&](vector<int>&w,int at,const vector<int>&b){w.insert(w.begin()+at,b.begin(),b.end());};
    auto firsts=[&](const Word&W0,int h){for(int i=0;i<=W0.n;i++)if(W0.u[i]==h)return i;return -1;};
    while((double)(clock()-t0)/CLOCKS_PER_SEC<secs){ int kind=rnd(4); static int st3[4]; 
      if(kind==3){ // d_x のあとに d_{x-1}: X だけの語
        int len=10+rnd(60); vector<int> w(len); for(int&a:w)a=rnd(100)<55?1:-1; analyze(w,R); vector<int> c; int mx=0; vector<int> M(len+1,0); for(int i=0;i<=len;i++){mx=max(mx,R.u[i]);M[i]=mx;}
        for(int i=0;i+1<len;i++)if(w[i]<0&&w[i+1]>0&&(R.ch[i]=='a')&&M[i]<=R.u[i]&&R.u[i]>=0)c.push_back(i); if(c.empty())continue; int d=c[rnd(c.size())]; int x=R.u[d]; cntr["  種3 候補"]++; w.resize(d+2); // いま x
        w.push_back(-1); if(rnd(2)){w.push_back(1);w.push_back(-1);} vector<int> v=valley(1+rnd(5)); int base=w.size(); ins(w,base,v); bool ok=false; int pos=w.size(); vector<int> w1; int k1=0;
        for(k1=0;k1<60;k1++){w1=w;for(int q=0;q<k1;q++){w1.push_back(1);w1.push_back(-1);} w1.push_back(1);w1.push_back(1);analyze(w1,R);auto it=R.typ.find(x-1);if(it!=R.typ.end()&&it->second==2&&R.d2[x-1]>d){ok=true;break;}}
        if(!ok)continue; ok=false; for(int k=0;k<120;k++){vector<int> w2=w1; for(int q=0;q<k;q++){w2.push_back(-1);w2.push_back(1);} w2.push_back(1); analyze(w2,R); auto it=R.typ.find(x); if(it!=R.typ.end()&&it->second==1){ok=true;w1=w2;break;}}
        if(ok){total++;checkWord(w1);} continue; }
      vector<int> w=seeds[rnd(seeds.size())]; analyze(w,R); vector<int> xs; for(auto&[x,ty]:R.typ)if(ty==1&&R.typ.count(x+1)&&R.typ[x+1]==1&&!(R.typ.count(x-1)&&R.typ[x-1]==1))xs.push_back(x); if(xs.empty())continue; int x=xs[rnd(xs.size())]; bool R0=R.d2[x]>R.d2[x+1];
      auto good=[&](const vector<int>&v){analyze(v,R);return R.typ.count(x)&&R.typ[x]==1&&R.typ.count(x+1)&&R.typ[x+1]==1&&!(R.typ.count(x-1)&&R.typ[x-1]==1)&&(R.d2[x]>R.d2[x+1])==R0;};
      if(kind==2){ int dy=R.d2[x+1],f2=firsts(R,x+2); if(f2>dy){ // d_y+2（高さ x+1）に下への寄り道、up-dip で埋め合わせ
          vector<int> b; int area=0; int nex=1+rnd(2); for(int e=0;e<nex;e++){ b.push_back(-1); int d=0; int L=1+rnd(6); int cnt=0; do{ if(d==0||rnd(2)){b.push_back(-1);d++;}else{b.push_back(1);d--;} area+=d; cnt++; }while(d>0&&cnt<40&&!(cnt>=L&&d==0)&&(cnt<L)); while(d>0){b.push_back(1);d--;area+=d;} b.push_back(1); }
          for(int k=0;k<area+3;k++){vector<int> w1=w; vector<int> b1=b; for(int q=0;q<k;q++){b1.push_back(-1);b1.push_back(1);} ins(w1,dy+2,b1); analyze(w1,R); if(!(R.typ.count(x)&&R.typ[x]==1))continue; int f=firsts(R,x+2); for(int k2=0;k2<area*2+60;k2++){vector<int> w2=w1; vector<int> c;for(int q=0;q<k2;q++){c.push_back(-1);c.push_back(1);} ins(w2,f,c); if(good(w2)){w=w2;total++;checkWord(w);break;}} break; } } }
      if(rnd(2)){ int q=x-6+(rnd(4)?0:rnd(6)); analyze(w,R); int f0=firsts(R,q-2),f=firsts(R,q); if(f0>=0&&!R.typ.count(q)){ // 面積 4 ちょうどの窓: (q,q-1,q-2,q-1) と up-dip 3つ
          vector<int> b; int pos=rnd(4); for(int z=0;z<=3;z++){ if(z==pos){b.push_back(-1);b.push_back(-1);b.push_back(1);b.push_back(1);} if(z<3){b.push_back(1);b.push_back(-1);} }
          for(int k=0;k<40;k++){ vector<int> w1=w; ins(w1,f,b); vector<int> c; for(int z=0;z<k;z++){c.push_back(-1);c.push_back(1);} ins(w1,f0,c); analyze(w1,R); if(R.typ.count(q)&&R.typ[q]==2){ if(good(w1)&&w1.size()<330){w=w1; total++; cntr["  きつい窓を植えた"]++; checkWord(w); for(int cut=0;cut<f0;cut+=1){ /* 左端を削って費用を減らす */ vector<int> w3(w.begin()+cut,w.end()); int sh=0;for(int z=0;z<cut;z++)sh+=w[z]; analyze(w3,R); if(R.typ.count(x-sh)&&R.typ[x-sh]==1&&R.typ.count(x+1-sh)&&R.typ.count(q-sh)&&R.typ[q-sh]==2){total++;checkWord(w3);} } } break; } } } }
      good(w); int np=1+rnd(3); for(int e=0;e<np;e++){ int q=x-1-rnd(6); analyze(w,R); if(R.typ.count(q))continue; int f=firsts(R,q); if(f<0)continue; vector<int> v=valley(rnd(4)); 
        for(int k=0;k<80;k++){vector<int> b=v; for(int z=0;z<k;z++){b.push_back(1);b.push_back(-1);} vector<int> w1=w; ins(w1,f,b); analyze(w1,R); if(R.typ.count(q)&&R.typ[q]==2){ if(good(w1)&&w1.size()<330){w=w1;total++;checkWord(w);} break; } } } }
    printf("words=%lld\n",total); }
  else if(mode=="grow"){ // 種の語から、順序を保ったまま特徴と小さい和をねらって歩く。引数: 種ファイル seed 秒
    vector<vector<int>> seeds; {FILE*f=fopen(av_[2],"r");char b[4096];while(fgets(b,4096,f)){vector<int>w;for(char*c=b;*c;c++)if(*c=='+')w.push_back(1);else if(*c=='-')w.push_back(-1);if(w.size())seeds.push_back(w);}fclose(f);}
    mt19937 g(atoi(av_[3])); double secs=atof(av_[4]); auto rnd=[&](int n){return (int)(g()%(unsigned)n);}; clock_t t0=clock(); auto el=[&]{return (double)(clock()-t0)/CLOCKS_PER_SEC;}; ll total=0; static Word R;
    while(el()<secs){ vector<int> w=seeds[rnd(seeds.size())]; int wq=rnd(64),feat=rnd(4); double ws=0.05+0.3*(rnd(100)/100.0);
      auto score=[&](const vector<int>&v,int&ord)->double{ analyze(v,R); double best=-1e9; for(auto&[x,ty]:R.typ){ if(ty!=1)continue; auto y=R.typ.find(x+1); if(y==R.typ.end()||y->second!=1)continue; auto z=R.typ.find(x-1); if(z!=R.typ.end()&&z->second==1)continue;
          int dx=R.d2[x],dy=R.d2[x+1],o=dx>dy; double s=-ws*sumc(R,x,R.n,false); int n=0;while(R.u[n]!=x+2)n++; for(int h=x-6;h<x;h++){auto it=R.typ.find(h);if((wq>>(h-x+6)&1)&&it!=R.typ.end()&&it->second==2)s+=3;}
          if(!o&&n>dy&&feat){int c=0;for(int q=dy+2;q<n;q++)if(R.u[q]<x)c++; s+=c?3+0.0*c:0; } if(z!=R.typ.end()&&R.d2[x-1]>dx)s+=4; if(s>best){best=s;ord=o;} } return best-0.01*v.size();};
      int o0=0,o1=0; double cur=score(w,o0); if(cur<-1e8)continue; int iters=8000; for(int it=0;it<iters&&el()<secs;it++){ double T=1.0*(1-(double)it/iters)+0.05; vector<int> v=w; for(int rep=1+rnd(3);rep--;){ int op=rnd(8),i=rnd(v.size());
          if(op==0)v[i]=-v[i]; else if(op==1){int j=rnd(v.size());swap(v[i],v[j]);} else if(op==2&&i+1<(int)v.size())swap(v[i],v[i+1]); else if(op==3&&v.size()>12)v.erase(v.begin()+i); else if(op==4&&v.size()<260)v.insert(v.begin()+i,rnd(2)?1:-1);
          else if(op==5&&v.size()<240){int a=rnd(2)?1:-1,k=1+rnd(4);for(int q=0;q<k;q++){v.insert(v.begin()+i,-a);v.insert(v.begin()+i,a);}} else if(op==6&&v.size()>30){int k=2*(1+rnd(4));if(i+k<=(int)v.size()){int s=0;for(int q=i;q<i+k;q++)s+=v[q];if(s==0)v.erase(v.begin()+i,v.begin()+i+k);}}
          else if(op==7){int k=2*(1+rnd(5)),j=rnd(v.size());if(i+k<=(int)v.size()&&v.size()<240){vector<int>b(v.begin()+i,v.begin()+i+k);int s=0;for(int a:b)s+=a;if(s==0)v.insert(v.begin()+j,b.begin(),b.end());}} }
        if(v==w)continue; double s=score(v,o1); if(s<-1e8||o1!=o0)continue; if(s>=cur||exp((s-cur)/T)*1000>rnd(1000)){w=v;cur=s;total++;checkWord(w);} } }
    printf("words=%lld\n",total); }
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
  cntr["  x-6 の窓 n>=1"]=winSeen;cntr["  x-6 の窓 ρ=p"]=winTight;cntr["  x-6 の窓 ρ=p, n>=2"]=winBig;
  for(auto&[a,b]:cntr)printf("%-40s %lld\n",a.c_str(),b); printf("min pair sums:"); int c=0;for(auto&[a,b]:minSum){if(c++<6||a>=1000)if(a<1012)printf(" %d:%lld",a,b);} printf("\nFAILS=%lld\n",fails); return fails!=0; }
