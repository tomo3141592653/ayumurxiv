// Second, independent check of (T1): every row of the K = 4 table is >= 1 on K <= b <= B_k.
// Written separately from v18_k_table.py (C++, 128-bit integers, no blocks, loops over u instead of q).
//   k_rows TABLE sieve  B0 B1 B2 B3 B4 [probe b ...]   Lemma K.5: Alow_k(b) = sum_{b'<=b} sum_{u | b'} floor(S_U*D_j(b'/u)/u) >= D_W*S_U
//   k_rows TABLE direct B0 B1 B2 B3 B4                 the definition: sum_{u<=b/K} floor(2^40*m_j(floor(b/u))/u) against 2^40*D_W
// Build: g++ -O2 -fopenmp -o k_rows k_rows.cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
typedef long long ll; typedef __int128 i128;
static const int K=4, NL=5; static const ll D_W=1LL<<30, S_U=1LL<<28;
static int level(ll u){ if(u%2==0) return 0; if(u%3==0) return 1; if(u%5==0) return 2; if(u%7==0) return 3; return 4; }
static i128 fdiv(i128 a, ll u){ i128 q=a/u; if(a%u!=0 && a<0) --q; return q; }   // floor, also for negative a
static std::string s128(i128 x){ if(x==0) return "0"; bool neg=x<0; if(neg) x=-x; std::string s; while(x>0){ s+=char('0'+(int)(x%10)); x/=10; } if(neg) s+='-'; std::reverse(s.begin(),s.end()); return s; }
int main(int argc,char**argv){
  if(argc<8){ fprintf(stderr,"usage\n"); return 2; }
  std::vector<std::vector<ll>> m(NL); ll Q=0;
  { FILE*f=fopen(argv[1],"r"); if(!f){ perror("table"); return 2; } char line[1024];
    std::vector<int> ks; std::vector<ll> qs,vs;
    while(fgets(line,sizeof line,f)){ if(line[0]=='#'||line[0]=='\n') continue; int k; ll q,v; if(sscanf(line,"%d %lld %lld",&k,&q,&v)!=3){ fprintf(stderr,"bad line\n"); return 2; }
      if(k<0||k>=NL||q<K||v<=0){ fprintf(stderr,"bad entry\n"); return 2; } ks.push_back(k); qs.push_back(q); vs.push_back(v); if(q>Q) Q=q; }
    fclose(f); for(int k=0;k<NL;k++) m[k].assign(Q+2,0);
    for(size_t i=0;i<ks.size();i++){ if(m[ks[i]][qs[i]]!=0){ fprintf(stderr,"duplicate entry\n"); return 2; } m[ks[i]][qs[i]]=vs[i]; }
    printf("table: %zu entries, support <= %lld\n",ks.size(),Q); }
  bool direct=!strcmp(argv[2],"direct"); ll B[NL]; for(int k=0;k<NL;k++) B[k]=atoll(argv[3+k]);
  std::vector<ll> probes; for(int i=8;i<argc;i++) probes.push_back(atoll(argv[i]));
  bool allok=true;
  if(!direct){
    const i128 ONE=(i128)D_W*S_U;
    std::vector<std::vector<ll>> nzq(NL); std::vector<std::vector<ll>> nzd(NL);      // nonzero differences D_j(q), K <= q <= Q+1
    for(int j=0;j<NL;j++) for(ll q=K;q<=Q+1;q++){ ll d=m[j][q]-m[j][q-1]; if(d!=0){ nzq[j].push_back(q); nzd[j].push_back(d); } }
    for(int k=0;k<NL;k++){
      ll Bk=B[k]; std::vector<i128> delta; std::vector<ll> dl;
      // increments fit in 64 bits (|term| <= 2^59, at most 6*2^59 per b); they are accumulated in 128 bits below anyway
      dl.assign(Bk+1,0);
      for(ll u=1;u<=Bk/K;u++){ int j=std::min(k,level(u)); const std::vector<ll>&qq=nzq[j]; const std::vector<ll>&dd=nzd[j];
        for(size_t i=0;i<qq.size();i++){ ll bp=u*qq[i]; if(bp>Bk) break; i128 t=fdiv((i128)S_U*dd[i],u);
          i128 nv=(i128)dl[bp]+t; if(nv>(((i128)1)<<62)||nv<-(((i128)1)<<62)){ fprintf(stderr,"increment out of range\n"); return 3; } dl[bp]=(ll)nv; } }
      i128 acc=0, mn=0, mx=0; ll argmn=-1; ll bad=0, eq=0;
      for(ll b=1;b<=Bk;b++){ acc+=dl[b]; if(acc>mx) mx=acc;
        if(b>=K){ if(argmn<0||acc<mn){ mn=acc; argmn=b; } if(acc<ONE){ if(bad<10) printf("  FAIL level %d b = %lld\n",k,b); bad++; } if(acc==ONE) eq++; }
        for(ll pb:probes) if(pb==b) printf("  probe level %d b = %lld: Alow = %s  Alow/ONE = %.15f\n",k,b,s128(acc).c_str(),(double)acc/(double)ONE); }
      printf("sieve level %d: K <= b <= %lld: failures %lld, min Alow - ONE = %s at b = %lld (first), rows with Alow = ONE: %lld, max Alow/ONE = %.6f\n",k,Bk,bad,s128(mn-ONE).c_str(),argmn,eq,(double)mx/(double)ONE);
      if(bad) allok=false; fflush(stdout); }
  } else {
    const i128 SC=((i128)1)<<40, ONE=SC*D_W;
    for(int k=0;k<NL;k++){
      ll Bk=B[k]; ll bad=0, amb=0; i128 mn=0; ll argmn=-1; std::vector<ll> amblist;
      #pragma omp parallel
      { ll lbad=0; i128 lmn=0; ll largmn=-1; std::vector<ll> lamb;
        #pragma omp for schedule(dynamic,64) nowait
        for(ll b=K;b<=Bk;b++){ i128 lo=0; ll nt=0;
          for(ll u=1;u<=b/K;u++){ ll q=b/u; if(q>Q) continue; ll v=m[std::min(k,level(u))][q]; if(v==0) continue; lo+=(SC*v)/u; nt++; }
          // 2^40*D_W*(true row) lies in [lo, lo+nt]
          if(lo>=ONE){ if(largmn<0||lo<lmn||(lo==lmn&&b<largmn)){ lmn=lo; largmn=b; } }
          else if(lo+nt<ONE){ lbad++; }
          else lamb.push_back(b); }
        #pragma omp critical
        { bad+=lbad; if(largmn>=0&&(argmn<0||lmn<mn||(lmn==mn&&largmn<argmn))){ mn=lmn; argmn=largmn; } amblist.insert(amblist.end(),lamb.begin(),lamb.end()); }
      }
      std::sort(amblist.begin(),amblist.end()); amb=amblist.size();
      printf("direct level %d: K <= b <= %lld: certainly below 1: %lld, undecided at scale 2^-70 (to be checked in rationals): %lld, least decided lower bound - 1 = %.3e at b = %lld\n",k,Bk,bad,amb,argmn<0?0.0:(double)(mn-ONE)/(double)ONE,argmn);
      if(amb){ printf("  undecided b:"); for(ll b:amblist) printf(" %lld",b); printf("\n"); }
      if(bad) allok=false; fflush(stdout); }
  }
  printf(allok?"ALL ROWS OK\n":"SOME ROW FAILED\n"); return allok?0:1;
}
