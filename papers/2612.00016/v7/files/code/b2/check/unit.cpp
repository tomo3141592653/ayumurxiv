// prop0・lp・table を総当たりと比べる
#define main main_back
#include "wide.cpp"
#undef main
#include <random>
#include <queue>
#include <vector>
#include <map>
int main(){ std::mt19937 rg(5); auto R=[&](int a,int b){return a+(int)(rg()%(b-a+1));};
  long bad=0,cut0=0,cutl=0,n=0,badb=0,feas=0;
  for(int it=0;it<300000;it++){ static St S; memset(&S,0,sizeof S); S.nv=R(1,4); S.ne=R(1,3); int inf[4];
    for(int i=0;i<S.nv;i++){S.lb[i]=R(0,2); inf[i]=R(0,1); S.ub[i]=inf[i]?INF:S.lb[i]+R(0,5);}
    // 隠した解を半分の回で入れる
    int z[4]; for(int i=0;i<S.nv;i++)z[i]=S.lb[i]+R(0,inf[i]?9:S.ub[i]-S.lb[i]);
    bool hid=R(0,1); for(int e=0;e<S.ne;e++){int s=0; for(int i=0;i<S.nv;i++){S.eq[e].v[i]=R(-7,7); s+=S.eq[e].v[i]*z[i];} S.eq[e].c=hid?-s:R(-30,30);}
    // 総当たり（無限は 14 まで）
    std::vector<std::vector<int>> sols; int y[4]; int tot=1; int lo[4],w[4]; for(int i=0;i<S.nv;i++){lo[i]=S.lb[i]; w[i]=(inf[i]?14:S.ub[i])-lo[i]+1; tot*=w[i];}
    for(int k=0;k<tot;k++){int q=k; for(int i=0;i<S.nv;i++){y[i]=lo[i]+q%w[i];q/=w[i];} bool ok=true; for(int e=0;e<S.ne&&ok;e++){int s=S.eq[e].c; for(int i=0;i<S.nv;i++)s+=S.eq[e].v[i]*y[i]; ok=s==0;} if(ok)sols.push_back(std::vector<int>(y,y+S.nv));}
    n++; feas+=!sols.empty(); static St T; T=S; bool l=lp(T); if(!l){cutl++; if(!sols.empty())bad++;} T=S; bool p=prop0(T); if(!p){cut0++; if(!sols.empty())bad++;} else for(auto&v:sols)for(int i=0;i<S.nv;i++)if(v[i]<T.lb[i]||v[i]>T.ub[i])badb++; }
  printf("式: 組 %ld 解あり %ld lp切り %ld 伝播切り %ld 誤り %ld 範囲の誤り %ld\n",n,feas,cutl,cut0,bad,badb);
  // 表
  g=Y=2; table(); const int M=130; long cmp=0,viol=0,loose=0;
  for(int rep=0;rep<60;rep++){ int Z=R(0,127),mh=R(LO+1,Y+1),L=R(LO,min(Y-2,mh)); // 状態 (u, 足した和 s): L から始めて後ろ向きに延ばす順に 0-1 ダイクストラ
    for(int u0=LO;u0<Y;u0++){ std::vector<std::vector<int>> d(Y-LO,std::vector<int>(2*M+1,99)); typedef std::pair<int,std::pair<int,int>> P; std::priority_queue<P,std::vector<P>,std::greater<P>> q;
      auto rel=[&](int c,int u,int s){ if(s<-M||s>M)return; if(c<d[u-LO][s+M]){d[u-LO][s+M]=c;q.push({c,{u,s}});} }; rel(0,u0,0);
      while(!q.empty()){auto t=q.top();q.pop(); int c=t.first,u=t.second.first,s=t.second.second; if(d[u-LO][s+M]<c)continue;
        if(u>LO)rel(c,u-1,s+u-1-L);
        if(u+1<=mh&&u+1<Y)rel(c+(Z>>(u+1-LO)&1),u+1,s+u+1-L);
        if(u==LO&&LO<=mh)for(int j=0;j<=6;j++)for(int b=j;b<=(j?60:0);b++)rel(c+(Z&1),LO,s-b-(2*j+1)*(L+1-LO)-(L-LO));
        if(u==Y-2&&mh>=Y)for(int a=1;a<=12;a++)for(int bb=0;bb<=(mh>=Y+1?12:0);bb++)rel(c+(Z>>(Y-1-LO)&1),Y-1,s+(a+1)*(Y-1-L)+(a+bb)*(Y-L)+bb*(Y+1-L)); }
      for(int G=-110;G<=110;G++){ int k=max(-C-1,min(C+1,G))+C+1; int tv=DT[ix(Z,mh,L,u0)+k],dv=min(30,d[L-LO][G+M]); cmp++; if(tv>dv)viol++; if(abs(G)<=40&&tv<dv)loose++; } } }
  printf("表: 比較 %ld 表が大きすぎる %ld （|G|≤40 で表のほうが小さい %ld）\n",cmp,viol,loose); }
