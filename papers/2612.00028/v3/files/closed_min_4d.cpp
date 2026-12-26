// Z^4 の箱の中で、持ち上げの無い閉じた面の集合のうち面積 24 以下のものを全部数える（codex のコードとは別の方法）。
// 奇数の辺を1本選び、それを含む面を1枚ずつ足す（前に試した枝は除く）。奇数の辺が無くなったら止める。
// 最小の S は閉じた真部分集合を持たない（持てば両方に持ち上げがあり、S にも持ち上げがある）ので、これで漏れない。
// 最小の S ではどの切り口も6枚以上。各面は2つの切り口に入るので 6*Σd <= 2|S|。
#include <bits/stdc++.h>
using namespace std; typedef bitset<256> LB;
int d[4]; int nl,nf; vector<array<int,4>> fl; vector<array<int,4>> fsg; vector<array<int,2>> fc; vector<vector<int>> lf; vector<int> lc; vector<array<int,6>> fkey;
int ncut, cap_, A=24; int cc[16], oc[16], par[256], st[400]; int used=0, odd=0; vector<int> S; long long leaves=0,nodes=0,bad=0,spec=0; map<int,long long> hist,hs; vector<int> npc; map<vector<int>,int> seen;
void leaf(){ for(int c=0;c<ncut;c++) if(cc[c]<6) return; leaves++; hist[S.size()]++;
  vector<LB> piv; vector<int> pb; map<int,int> cnt; LB b; vector<int> sum(nl,0);
  for(int f:S) for(int k=0;k<4;k++) sum[fl[f][k]]+=fsg[f][k];
  for(int l=0;l<nl;l++) if((sum[l]/2)&1) b[l]=1;
  auto red=[&](LB v){ for(size_t i=0;i<piv.size();i++) if(v[pb[i]]) v^=piv[i]; return v; };
  for(int f:S){ LB v; for(int k=0;k<4;k++) v.flip(fl[f][k]); v=red(v); if(v.any()){ int i=v._Find_first(); for(auto&w:piv) if(w[i]) w^=v; piv.push_back(v); pb.push_back(i);} }
  LB r=red(b); if(r.none()) return;
  bad++; int e=0; for(int f=0;f<nf;f++){ bool in=false; for(int g:S) in|=(g==f); if(in) continue; LB v; for(int k=0;k<4;k++) v.flip(fl[f][k]); if(red(v)==r) e++; }
  spec+=e; hs[e]++; vector<int> T=S; sort(T.begin(),T.end()); seen[T]++; }
void add(int f,int s){ st[f]=s>0?1:0; used+=s; for(int c:fc[f]) cc[c]+=s; for(int l:fl[f]){ if(par[l]){odd--;oc[lc[l]]--;} else {odd++;oc[lc[l]]++;} par[l]^=1; } }
void rec(){ nodes++; if(odd==0){ leaf(); return; }
  if(used+(odd+3)/4>A) return; int tot=0;
  for(int c=0;c<ncut;c++){ int need=cc[c]+(oc[c]+1)/2; if(need>cap_) return; tot+=max(6,need);} if(tot>2*A) return;
  int best=-1,bn=99; for(int l=0;l<nl;l++) if(par[l]){ int n=0; for(int f:lf[l]) n+=st[f]==0; if(n<bn){bn=n;best=l; if(n<=1)break;} } if(bn==0) return;
  vector<int> done; for(int f:lf[best]) if(st[f]==0){ add(f,1); S.push_back(f); rec(); S.pop_back(); add(f,-1); st[f]=-1; done.push_back(f);} for(int f:done) st[f]=0; }
int main(int c,char**v){ for(int i=0;i<4;i++) d[i]=atoi(v[i+1]); int sd=d[0]+d[1]+d[2]+d[3]; cap_=2*A-6*(sd-1);
  map<array<int,5>,int> li; auto cells=[&](auto fn){ for(int a=0;a<=d[0];a++)for(int b=0;b<=d[1];b++)for(int e=0;e<=d[2];e++)for(int g=0;g<=d[3];g++) fn(array<int,4>{a,b,e,g}); };
  int off[4],o=0; for(int i=0;i<4;i++){off[i]=o;o+=d[i];} ncut=o;
  cells([&](array<int,4> x){ for(int i=0;i<4;i++) if(x[i]<d[i]){ li[{x[0],x[1],x[2],x[3],i}]=nl++; lc.push_back(off[i]+x[i]); } });
  lf.resize(nl); auto L=[&](array<int,4> x,int i){return li[{x[0],x[1],x[2],x[3],i}];};
  cells([&](array<int,4> x){ for(int i=0;i<4;i++)for(int j=i+1;j<4;j++) if(x[i]<d[i]&&x[j]<d[j]){ auto xi=x,xj=x; xi[i]++; xj[j]++; array<int,4> q{L(x,i),L(xi,j),L(xj,i),L(x,j)}; fl.push_back(q); fsg.push_back({1,1,-1,-1}); fc.push_back({off[i]+x[i],off[j]+x[j]}); for(int l:q) lf[l].push_back(nf); nf++; } });
  assert(nl<=256&&nf<400);
  for(int f=0;f<nf;f++) if(fc[f][0]==0||fc[f][1]==0){ add(f,1); S={f}; rec(); add(f,-1); st[f]=-1; }
  printf("%d%d%d%d links %d faces %d cap %d nodes %lld closed(all cuts>=6) %lld nolift %lld distinct %zu special %lld |",d[0],d[1],d[2],d[3],nl,nf,cap_,nodes,leaves,bad,seen.size(),spec); for(auto&h:hist) printf(" %d:%lld",h.first,h.second); printf(" | special/S:"); for(auto&h:hs) printf(" %d:%lld",h.first,h.second);
  if(seen.size()){ printf("\n S0:"); for(int f:seen.begin()->first) printf(" %d",f);} puts(""); }
