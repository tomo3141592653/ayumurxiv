// 別の目の検査: settle の列の整理が、列の生成する半群（0 以上の整数結合の集合）を変えないか
#define main ws_main
#include "../ws.cpp"
#undef main
#include <random>
static mt19937 rng(777);
static int ri(int a,int b){ return a+(int)(rng()%(unsigned)(b-a+1)); }
typedef vector<int> V;
static bool inMonoid(const V&x,const vector<V>&gen,size_t i,V cur,int depth){ // 係数 0..14 の総当たり
  if(i==gen.size()) return cur==x;
  for(int m=0;m<=14;m++){ if(inMonoid(x,gen,i+1,cur,depth)) return true; for(size_t r=0;r<cur.size();r++) cur[r]+=gen[i][r]; }
  return false; }
int main(int c,char**v){ initR(); LO=-5; Y=6; REQm=(1u<<5)|(1u<<6); FORBm=0; Qm=0; Qlow=true; int N=c>1?atoi(v[1]):3000; long bad=0,red=0,dead=0,big=0;
  for(int it=0;it<N;it++){
    State s; memset(&s,0,sizeof s); s.H=Y; s.mn=true; s.nblk=3; s.neq=ri(0,1); int nr=6+s.neq; int nbase=ri(1,3),k=nbase+ri(1,4);
    vector<V> col(k+1,V(nr,0));
    for(int w=1;w<=nbase;w++) for(int i=0;i<nr;i++) if(ri(0,1)) col[w][i]=ri(-2,2);
    for(int w=nbase+1;w<=k;w++){ int mode=ri(0,4); int a=ri(1,nbase),b=ri(1,nbase);
      if(mode==0) col[w]=col[a]; else if(mode==1){ int m=ri(2,7); for(int i=0;i<nr;i++) col[w][i]=m*col[a][i]; }
      else if(mode==2){ for(int i=0;i<nr;i++) col[w][i]=col[a][i]+col[b][i]; }
      else if(mode==3){ for(int i=0;i<nr;i++) col[w][i]=-col[a][i]; }
      else { int m=ri(1,2); for(int i=0;i<nr;i++) col[w][i]=col[a][i]+m*col[b][i]; } }
    vector<int> perm(k); for(int i=0;i<k;i++) perm[i]=i+1; shuffle(perm.begin(),perm.end(),rng);
    auto rowAt=[&](int i,int cst){ Row r=konst(cst); for(int w=1;w<=k;w++) r.a[w]=col[perm[w-1]][i]; return r; };
    for(int i=0;i<3;i++) for(int z=0;z<2;z++) s.blk[i][z]=rowAt(i*2+z,i*10+z);   // 定数で行を見分ける
    for(int i=0;i<s.neq;i++) s.eq[i]=rowAt(6+i,0);                               // 0 は必ず解
    State t; cp(&t,s); int d=0; Key key; if(!settle(t,d,&key,false)){ dead++; bad++; printf("解があるのに死んだ\n"); continue; }
    if(t.nc<k) red++;
    // t の列を取り出す（塊の順は定数で戻す。式の符号は反転しているかもしれないので両方を試す）
    for(int sg=1;sg>=-1;sg-=2){
      vector<V> gen; for(int w=1;w<=t.nc;w++){ V x(nr,0); for(int i=0;i<t.nblk;i++) for(int z=0;z<2;z++){ int id=t.blk[i][z].a[0]; x[(id/10)*2+id%10]=t.blk[i][z].a[w]; } for(int i=0;i<t.neq;i++) x[6+i]=sg*t.eq[i].a[w]; gen.push_back(x); }
      if(gen.size()>4){ if(sg==1) big++; break; }
      bool ok=true; for(int w=1;w<=k&&ok;w++) if(!inMonoid(col[w],gen,0,V(nr,0),0)) ok=false;
      // 残った列が元の列のどれかであること
      for(auto&g:gen){ bool f=false; for(int w=1;w<=k;w++) if(col[w]==g) f=true; if(!f) ok=false; }
      if(ok) break;
      if(sg==-1||t.neq==0){ bad++; if(bad<5){ printf("半群が変わった k=%d→%d neq=%d\n",k,(int)t.nc,s.neq); for(int i=0;i<nr;i++){ for(int w=1;w<=k;w++) printf("%4d",col[w][i]); printf("   |"); for(auto&g:gen) printf("%4d",g[i]); puts(""); } } break; }
    }
  }
  printf("列の検査: %d 回、列が減った %ld、列が多くて飛ばした %ld、誤り %ld\n",N,red,big,bad); return bad?1:0; }
