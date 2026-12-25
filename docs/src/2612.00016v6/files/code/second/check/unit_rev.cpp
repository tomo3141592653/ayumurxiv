// 別の目の単体検査: simplifyEq+eqFeasible、settle の列の整理、testW を総当たりと比べる。ws.cpp は書き換えずに取り込む
#define main ws_main
#include "../ws.cpp"
#undef main
#include <set>
#include <random>
static mt19937 rng(12345);
static int ri(int a,int b){ return a+(int)(rng()%(unsigned)(b-a+1)); }
static void initG(){ initR(); LO=-5; Y=6; Yh=1; REQm=(1u<<5)|(1u<<6); FORBm=0; Qm=0; Qlow=true; K=12; }
// 行の値
static int val(const Row&r,const int*n){ int x=r.a[0]; for(int v=1;v<=MAXV;v++) x+=r.a[v]*n[v]; return x; }
// 箱 [0,B]^k を全部回す
template<class F> static void box(int k,int B,F f){ int n[NL]={0}; while(true){ f(n); int i=1; while(i<=k&&++n[i]>B) n[i++]=0; if(i>k) break; } }
static int usedCols(State&s){ int m=0; eachRow(s,[&](Row&r){ for(int v=1;v<=MAXV;v++) if(r.a[v]) m=max(m,v); }); return m; }
// 検査1: 方程式の簡約。観測する行（blk の 6 行）の、解の上での値の集合が変わらないか。解があるのに「なし」と言わないか
static long t1(int N){
  long bad=0,infeas=0,feas=0;
  for(int it=0;it<N;it++){
    State s; memset(&s,0,sizeof s); s.H=Y; int k=ri(1,4); s.neq=ri(1,3); s.nblk=2;
    for(int i=0;i<s.neq;i++){ Row r=konst(ri(-4,4)); for(int v=1;v<=k;v++) if(ri(0,2)) r.a[v]=ri(-3,3); s.eq[i]=r; }
    for(int i=0;i<2;i++) for(int z=0;z<2;z++){ Row r=konst(ri(-3,3)); for(int v=1;v<=k;v++) if(ri(0,1)) r.a[v]=ri(-2,2); s.blk[i][z]=r; }
    const int B=6; set<vector<int>> before,after;
    box(k,B,[&](int*n){ for(int i=0;i<s.neq;i++) if(val(s.eq[i],n)) return; vector<int> x; for(int i=0;i<2;i++) for(int z=0;z<2;z++) x.push_back(val(s.blk[i][z],n)); before.insert(x); });
    State t; cp(&t,s); bool ok=simplifyEq(t)&&eqFeasible(t);
    if(!ok){ infeas++; if(!before.empty()){ bad++; if(bad<4){ printf("検査1: 解があるのに解なし k=%d\n",k); for(int i=0;i<s.neq;i++){ for(int v=0;v<=k;v++) printf("%d ",s.eq[i].a[v]); puts(""); } } } continue; }
    feas++;
    // 簡約のあと: 残った式を満たす箱の上での値の集合が、前の集合を含むか（含まなければ続け方を失っている）
    int k2=max(usedCols(t),1); if(k2>5) continue;
    box(k2,B,[&](int*n){ for(int i=0;i<t.neq;i++) if(val(t.eq[i],n)) return; vector<int> x; for(int i=0;i<2;i++) for(int z=0;z<2;z++) x.push_back(val(t.blk[i][z],n)); after.insert(x); });
    for(auto&x:before) if(!after.count(x)){ bad++; if(bad<4){ printf("検査1: 値が失われた k=%d neq=%d\n",k,s.neq); for(int i=0;i<s.neq;i++){ for(int v=0;v<=k;v++) printf("%d ",s.eq[i].a[v]); puts(""); } } break; }
    // 逆向き（簡約で値が増えていないか）は弱くなるだけなので数えるだけ
  }
  printf("検査1: %d 回、解なしと判定 %ld、解あり %ld、誤り %ld\n",N,infeas,feas,bad); return bad;
}
// 検査2: settle の列の整理
static long t2(int N){
  long bad=0,red=0,dead=0,grew=0;
  for(int it=0;it<N;it++){
    State s; memset(&s,0,sizeof s); s.H=Y; s.mn=true; int k=ri(2,6); s.nblk=3; s.neq=ri(0,2); s.g=0;
    int nr=6+s.neq; vector<vector<int>> col(k+1,vector<int>(nr,0));
    for(int v=1;v<=k;v++){ int mode=ri(0,5);
      if(v>=2&&mode==0){ col[v]=col[ri(1,v-1)]; }
      else if(v>=2&&mode==1){ int w=ri(1,v-1),m=ri(2,6); for(int i=0;i<nr;i++) col[v][i]=m*col[w][i]; }
      else if(v>=3&&mode==2){ int w=ri(1,v-1),z=ri(1,v-1); for(int i=0;i<nr;i++) col[v][i]=col[w][i]+col[z][i]; }
      else if(mode==3&&v>=2){ int w=ri(1,v-1); for(int i=0;i<nr;i++) col[v][i]=-col[w][i]; }
      else for(int i=0;i<nr;i++) if(ri(0,2)==0) col[v][i]=ri(-2,2); }
    // 列の順をかき混ぜる
    vector<int> perm(k); for(int i=0;i<k;i++) perm[i]=i+1; shuffle(perm.begin(),perm.end(),rng);
    auto rowAt=[&](int i){ Row r=konst(ri(-2,2)); for(int v=1;v<=k;v++) r.a[v]=col[perm[v-1]][i]; return r; };
    for(int i=0;i<3;i++) for(int z=0;z<2;z++) s.blk[i][z]=rowAt(i*2+z);
    for(int i=0;i<s.neq;i++) s.eq[i]=rowAt(6+i);
    const int B=2; set<vector<int>> before,after;
    auto vec=[&](State&q,int*n){ vector<vector<int>> bl; for(int i=0;i<q.nblk;i++) bl.push_back({val(q.blk[i][0],n),val(q.blk[i][1],n)}); sort(bl.begin(),bl.end()); vector<int> x; for(auto&b:bl){ x.push_back(b[0]); x.push_back(b[1]); } return x; };
    box(k,B,[&](int*n){ for(int i=0;i<s.neq;i++) if(val(s.eq[i],n)) return; before.insert(vec(s,n)); });
    State t; cp(&t,s); int d=0; Key key; bool alive=settle(t,d,&key,false);
    if(!alive){ dead++; if(!before.empty()){ bad++; if(bad<4) printf("検査2: 解があるのに死んだ\n"); } continue; }
    if(t.nblk!=3||d!=0){ printf("検査2: 塊が消えた/費用 %d\n",d); bad++; continue; }
    int k2=t.nc; if(k2<k) red++; if(k2>4){ continue; }
    box(max(k2,1),14,[&](int*n){ for(int i=0;i<t.neq;i++) if(val(t.eq[i],n)) return; after.insert(vec(t,n)); });
    bool miss=false; for(auto&x:before) if(!after.count(x)) miss=true;
    if(miss){ after.clear(); int BB=k2<=1?400:k2==2?120:k2==3?45:24; box(max(k2,1),BB,[&](int*n){ for(int i=0;i<t.neq;i++) if(val(t.eq[i],n)) return; after.insert(vec(t,n)); }); }
    for(auto&x:before) if(!after.count(x)){ bad++; if(bad<6){ printf("検査2: 値が失われた k=%d→%d neq=%d\n",k,k2,s.neq);
        for(int i=0;i<nr;i++){ for(int v=1;v<=k;v++) printf("%3d",col[perm[v-1]][i]); puts(""); } } break; }
  }
  printf("検査2: %d 回、列が減った %ld、死んだ %ld、誤り %ld\n",N,red,dead,bad); return bad;
}
// 検査3: testW。偽なら、式を満たす (j,b) のどの値でも余りが r を超えるはず
static long t3(int N){
  long bad=0,cut=0,pass=0;
  for(int it=0;it<N;it++){
    State s; memset(&s,0,sizeof s); s.H=Y; s.mn=true; s.u=0; int nb=ri(0,3); int sg=ri(0,3); s.nblk=nb; s.g=nb; s.e[0]=nb+sg; if(s.e[0]==0) continue;
    s.A2[0]=-ri(0,2); int b=ri(1,6); int k=0; int kind[3];
    for(int i=0;i<nb;i++){ kind[i]=ri(1,2); Lin J(kind[i]),Bq(kind[i]); if(kind[i]==2){ int a=++k,c=++k; J.add(a,1,0); Bq.add(a,1,0).add(c,2,0); } s.blk[i][0]=toRow(J); s.blk[i][1]=toRow(Bq); }
    if(k==0&&ri(0,1)) k=1;
    s.neq=ri(0,2); for(int i=0;i<s.neq;i++){ Row r=konst(ri(-5,3)); for(int v=1;v<=max(k,1);v++) if(ri(0,1)) r.a[v]=ri(-2,2); s.eq[i]=r; }
    { State t; cp(&t,s); if(!simplifyEq(t)||!eqFeasible(t)) continue; }   // 元から解なしの状態は探索に現れない
    bool got=testW(s,b); int r=b-1-s.A2[0];
    // 総当たり
    bool any=false;
    box(max(k,1),k>4?5:7,[&](int*n){ if(any) return; for(int i=0;i<s.neq;i++) if(val(s.eq[i],n)) return;
      int j[3],bb[3]; for(int i=0;i<nb;i++){ j[i]=val(s.blk[i][0],n); bb[i]=val(s.blk[i][1],n); if(bb[i]>j[i]*j[i]) return; }
      // 外/中/谷 の選び方を全部
      int tot3=1; for(int i=0;i<nb;i++) tot3*=3;
      for(int c=0;c<tot3&&!any;c++){ int x=c,out=0,in=0,un=0,valley=0; bool ok=true; for(int i=0;i<nb;i++){ int o=x%3; x/=3; if(o==0) out++; else if(o==1){ in++; un+=bb[i]; } else { if(j[i]<2||bb[i]<4) ok=false; valley++; in++; un+=bb[i]-4; } }
        if(!ok||valley>1) continue;
        for(int si=0;si<=sg;si++){ int tot=out+(sg-si)+max(un,max(0,in+si-3)); if(tot<=r) any=true; } } });
    if(got) pass++; else { cut++; if(any&&r<=4){ bad++; if(bad<4) printf("検査3: 通れるのに切った nb=%d sg=%d r=%d neq=%d\n",nb,sg,r,s.neq); } }
    if(r>4&&!got){ bad++; printf("検査3: r>4 で切った\n"); }
  }
  printf("検査3: %d 回、切った %ld、通した %ld、誤り %ld\n",N,cut,pass,bad); return bad;
}
int main(int c,char**v){ initG(); int w=c>1?atoi(v[1]):0; long b=0; if(w==0||w==1) b+=t1(c>2?atoi(v[2]):200000); if(w==0||w==2) b+=t2(c>2?atoi(v[2]):20000); if(w==0||w==3) b+=t3(c>2?atoi(v[2]):100000); return b?1:0; }
