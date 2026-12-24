// 請求をまとめた下限。同じ高さ L の請求 i, j の証人の時刻の間では Σ(u−L) が V_i − V_j ちょうど動く（V の差は時刻によらない）。
// だから L の請求を全部閉じる道の、Z の高さからの下りの数は、「今の先頭 → 最初の証人 → 次の証人 …」の表の値の和の、順番についての最小以上。
// 高さの集合 Z が重ならなければ、別の L の下限は足せる。
static inline int tmin(int Z,int mh,int L,int u,long lo,long hi){ // −V ∈ [−hi, −lo] の最小
  int g0=(int)max(-(long)C-1,min((long)C+1,-hi))+C+1,g1=(int)max(-(long)C-1,min((long)C+1,-lo))+C+1; const unsigned char*t=DT+ix(Z,mh,L,u); int m=30; for(int g=g0;g<=g1;g++)if(t[g]<m)m=t[g]; return m; }
struct Lev{int n; long lo[6],hi[6],dl[6][6],dh[6][6];};
static int chain(const Lev&v,int Z,int mh,int L,int u){ int n=v.n; if(n==1)return tmin(Z,mh,L,u,v.lo[0],v.hi[0]); int g[6][6],f[64][6]; for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j)g[i][j]=tmin(Z,mh,L,L,v.dl[i][j],v.dh[i][j]);
  for(int m=1;m<1<<n;m++)for(int i=0;i<n;i++)f[m][i]=99; for(int i=0;i<n;i++)f[1<<i][i]=tmin(Z,mh,L,u,v.lo[i],v.hi[i]);
  for(int m=1;m<1<<n;m++)for(int i=0;i<n;i++)if(f[m][i]<99)for(int j=0;j<n;j++)if(!(m>>j&1))f[m|1<<j][j]=min(f[m|1<<j][j],f[m][i]+g[i][j]);
  int b=99; for(int i=0;i<n;i++)b=min(b,f[(1<<n)-1][i]); return b; }
// まだ読んでいない必要な d_h（h ≤ y−2）: 上り r = f_{h+2}−1 の証人 σ（高さ h、σ ≤ d_h < t）が t より左にある（b2/proof.md §4）。
// h+2 をもう通らないなら r は既知で、σ から t までは請求 (h, P_{h+2})（高さ ≤ h+1）と同じ。通るなら、h+2 から今の高さまでの下りと、σ から r までの道（V=1、高さ ≤ h+1）が別々に要る
static bool unread(const St&S,int need,const int*sl,const int*od,int base){ for(int h=LO;h<=Y-2;h++)if(need>>(h+OF)&1){ const bool c1=S.u<h+2,c2=S.maxh>=h+2; if(c1&&!S.pv[h+2+OF])continue; long lo=0,hi=0; if(c1)rng(S,S.P[h+2+OF],lo,hi);
    int Z=0,sub=0; for(int a=0;a<nH;a++){ int k=od[a]; Z|=1<<k; sub+=sl[k]; if(a+1<nH&&sl[od[a+1]]==0)continue; if(sub>25)break; int m=99; if(c1)m=tmin(Z,h+1,h,S.u,lo,hi); if(c2){ int d=tmin(Z,h+1,h,h+1,1,1); for(int x=S.u+1;x<=h+2&&x<Y;x++)d+=Z>>(x-LO)&1; m=min(m,d); } if(base+m-sub>=K)return true; } }
  return false; }
static bool pruned(const St&S){ const int need=needT&~S.found; if(!S.nq&&!need)return false; int l[20],sl[20],od[20]; static Lev lv[20]; for(int k=0;k<nH;k++)lv[k].n=0;
  for(int h=LO;h<Y;h++){int k=h-LO,i=h+OF; l[k]=LB(S,h); sl[k]=max(0,l[k]-S.c[i]+(Q[i-1]?2:0)+(dposs(S,i)&&h<=S.maxh?1:0)); od[k]=k;}
  for(int a=1;a<nH;a++)for(int b=a;b>0&&sl[od[b]]<sl[od[b-1]];b--)swap(od[b],od[b-1]);
  if(need){int b=0; for(int k=0;k<nH;k++)b+=l[k]; if(unread(S,need,sl,od,b))return true; if(!S.nq)return false;}
  int who[20][6]; for(int i=0;i<S.nq;i++){ const R&r=S.q[i]; Lev&v=lv[r.L-LO]; if(v.n==6)continue; int a=v.n; rng(S,r.V,v.lo[a],v.hi[a]);
    for(int b=0;b<a;b++){ E d=add(r.V,S.q[who[r.L-LO][b]].V,-1); long lo,hi; rng(S,d,lo,hi); v.dl[b][a]=lo;v.dh[b][a]=hi;v.dl[a][b]=-hi;v.dh[a][b]=-lo; } who[r.L-LO][a]=i; v.n++; }
  for(int j=LO-1;j<Y-1;j++){ if(j>=LO&&!FL[j+OF])continue; int base=j>=LO?FL[j+OF]:0; for(int h=j+1;h<Y;h++)base+=l[h-LO]; if(base>=K)return true;
    // 高さごとに {L}, {L+1}, {L, L+1} を割り当てて足す
    int f0=0,f1=-99; // L までの高さを使った値: f0 = L がまだ空いている、f1 = L は下の段が使った
    for(int L=LO;L<=Y-2;L++){ int k=L-LO,n0=-99,n1=-99; int mx=max(f0,f1); n0=mx; const Lev&v=lv[k];
      if(v.n){ int a=1<<k,b=2<<k; bool oa=L>j,ob=L+1>j; if(oa&&f0>=0)n0=max(n0,f0+max(0,chain(v,a,S.maxh,L,S.u)-sl[k])); if(ob){ n1=mx+max(0,chain(v,b,S.maxh,L,S.u)-sl[k+1]); if(oa&&f0>=0)n1=max(n1,f0+max(0,chain(v,a|b,S.maxh,L,S.u)-sl[k]-sl[k+1])); } }
      f0=n0;f1=n1; }
    if(base+max(f0,f1)>=K)return true;
    for(int L=LO;L<=Y-2;L++){ const Lev&v=lv[L-LO]; if(!v.n)continue; int Z=0,sub=0; for(int a=0;a<nH;a++){int k=od[a]; if(k+LO<=j)continue; Z|=1<<k; sub+=sl[k]; if(a+1<nH&&sl[od[a+1]]==0)continue; if(sub>25)break; if(base+chain(v,Z,S.maxh,L,S.u)-sub>=K)return true; } } }
  return false; }
