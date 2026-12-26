// gen.py と同じ共通部（b2/back/back.cpp から: 区間の伝播 prop0、単体法 lp、費用の表 table）
static inline E add(E a,const E&b,int k=1){a.c+=k*b.c;for(int i=0;i<NV;i++)a.v[i]+=k*b.v[i];return a;}
static bool prop0(St&S){ // 区間の伝播
  for(int it=0;it<20;it++){bool ch=false; for(int e=0;e<S.ne;e++){const E&q=S.eq[e]; long lo=q.c,hi=q.c;int il=0,ih=0; 
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i]; if(a<-1e14)il++; else lo+=a; if(b>1e14)ih++; else hi+=b;}
      if((!il&&lo>0)||(!ih&&hi<0))return false;
      for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; long a=k>0?(long)k*S.lb[i]:(S.ub[i]>=INF?-1e15:(long)k*S.ub[i]), b=k>0?(S.ub[i]>=INF?1e15:(long)k*S.ub[i]):(long)k*S.lb[i];
        bool af=a>-1e14,bf=b<1e14; // k z = −(残り)
        if(il-(af?0:1)==0){ long rl=lo-(af?a:0); long m=-rl; // k z ≤ m
          if(k>0){long z=m>=0?m/k:-((-m+k-1)/k); if(z<S.ub[i]){S.ub[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?((-m)+kk-1)/kk:-(m/kk); if(z>S.lb[i]){S.lb[i]=z;ch=true;}} }
        if(ih-(bf?0:1)==0){ long rh=hi-(bf?b:0); long m=-rh; // k z ≥ m
          if(k>0){long z=m>=0?(m+k-1)/k:-((-m)/k); if(z>S.lb[i]){S.lb[i]=z;ch=true;}} else {long kk=-k; long z=(-m)>=0?(-m)/kk:-((m+kk-1)/kk); if(z<S.ub[i]){S.ub[i]=z;ch=true;}} }
        if(S.ub[i]<INF&&S.lb[i]>S.ub[i])return false; if(S.lb[i]>INF/4)return true; /* 発散: 判定を LP に任せる */
        if(ch)goto nxt; } nxt:; if(ch)break; }
    if(!ch)return true; }
  return true; }
// 式の組が 0 以上の有理数の解を持つか（lb, ub つき）。整数を保つ掃き出しの単体法（Bland の規則、__int128）。解が無いと分かったときだけ false
typedef __int128 LL; static long long lpn=0,lpcut=0,lpof=0;
static void rng(const St&S,const E&q,long&lo,long&hi);
static bool lp(const St&S){ int nv=S.nv,m=S.ne; static LL a[70][190]; int fin[NV],nf=0; for(int i=0;i<nv;i++)if(S.ub[i]<INF)fin[nf++]=i; int M=m+nf,Nn=nv+nf; if(M>66||Nn+M>=189)return true; lpn++;
  for(int r=0;r<M;r++)for(int j=0;j<=Nn+M;j++)a[r][j]=0;
  for(int r=0;r<m;r++){ LL b=-(LL)S.eq[r].c; for(int i=0;i<nv;i++){a[r][i]=S.eq[r].v[i]; b-=(LL)S.eq[r].v[i]*S.lb[i];} a[r][Nn+M]=b; }
  for(int k=0;k<nf;k++){int r=m+k; a[r][fin[k]]=1;a[r][nv+k]=1;a[r][Nn+M]=S.ub[fin[k]]-S.lb[fin[k]];}
  int bs[70]; for(int r=0;r<M;r++){ if(a[r][Nn+M]<0)for(int j=0;j<=Nn+M;j++)a[r][j]=-a[r][j]; a[r][Nn+r]=1; bs[r]=Nn+r; }
  // 目的: 人工変数の和を最小に。z[j] = Σ_r a[r][j]（分母 D 共通）
  static LL z[190]; for(int j=0;j<=Nn+M;j++){z[j]=0; if(j<Nn||j==Nn+M)for(int r=0;r<M;r++)z[j]+=a[r][j];} LL D=1; const LL BIG=(LL)1<<60;
  for(int it=0;it<400;it++){ if(z[Nn+M]==0)return true; int e=-1; for(int j=0;j<Nn;j++)if(z[j]>0){e=j;break;} if(e<0){lpcut++;return false;}
    int l=-1; for(int r=0;r<M;r++)if(a[r][e]>0){ if(l<0){l=r;continue;} LL x=a[r][Nn+M]*a[l][e],y=a[l][Nn+M]*a[r][e]; if(x<y||(x==y&&bs[r]<bs[l]))l=r; } if(l<0){lpof++;return true;}
    LL p=a[l][e]; for(int r=0;r<M;r++)if(r!=l){LL f=a[r][e]; for(int j=0;j<=Nn+M;j++){ a[r][j]=(a[r][j]*p-f*a[l][j])/D; if(a[r][j]>BIG||a[r][j]<-BIG){lpof++;return true;} } }
    LL f=z[e]; for(int j=0;j<=Nn+M;j++){z[j]=(z[j]*p-f*a[l][j])/D; if(z[j]>BIG||z[j]<-BIG){lpof++;return true;}} D=p; bs[l]=e; }
  lpof++; return true; }
static bool prop(St&S){ static int l0[NV],u0[NV]; memcpy(l0,S.lb,sizeof l0);memcpy(u0,S.ub,sizeof u0); if(!prop0(S))return false; if(S.ne<2)return true;
  St&T=S; int l1[NV],u1[NV]; memcpy(l1,S.lb,sizeof l1);memcpy(u1,S.ub,sizeof u1); memcpy(T.lb,l0,sizeof l0);memcpy(T.ub,u0,sizeof u0); bool ok=lp(T); memcpy(S.lb,l1,sizeof l1);memcpy(S.ub,u1,sizeof u1); return ok; }
static void rng(const St&S,const E&q,long&lo,long&hi){lo=hi=q.c; for(int i=0;i<S.nv;i++){int k=q.v[i]; if(!k)continue; if(k>0){lo+=(long)k*S.lb[i]; hi+=S.ub[i]>=INF?(long)1e12:(long)k*S.ub[i];} else {hi+=(long)k*S.lb[i]; lo-=S.ub[i]>=INF?(long)1e12:(long)-k*S.ub[i];}}}
// 残った請求を満たすのに要る下りの数の下限の表。D[Z][maxh][L][u][G]: 今の先頭の高さ u から前に延ばして、高さ L の時刻までに
// Σ(u−L) をちょうど G 足すとき、Z に入る高さからの下りの数の最小。|G| > C は 0 とする（切らない側）
// 残り G は −C..C と、両端の外をまとめた目印（G<−C、G>C）で持つ。外の目印からは、一歩で届きうる所すべてに移れるとする（切らない側）。
const int C=60, W2=2*C+3; static unsigned char *DT; static int nH,nM;
static inline size_t ix(int Z,int mh,int L,int u){return ((((size_t)Z*nM+mh-LO)*nH+L-LO)*nH+u-LO)*W2;} // +G+C+1
static void table(){ nH=Y-LO; nM=Y+2-LO; size_t sz=(size_t)(1<<nH)*nM*nH*nH*W2; DT=(unsigned char*)malloc(sz); memset(DT,30,sz);
  for(int Z=0;Z<1<<nH;Z++)for(int mh=LO;mh<=Y+1;mh++)for(int L=LO;L<=Y-2;L++){ unsigned char*T[20]; for(int u=LO;u<Y;u++)T[u-LO]=DT+ix(Z,mh,L,u);
    // 高さ h へ1歩（δ = h−L を足す）: 残り g（添字 0..W2−1）から
    auto step=[&](int g,int h)->int{ int d=h-L; unsigned char*t=T[h-LO]; 
        if(g==W2-1){int m=t[W2-1]; for(int q=1;q<=d;q++)m=min(m,(int)t[W2-1-q]); return m;}
        if(g==0){int m=t[0]; for(int q=1;q<=-d;q++)m=min(m,(int)t[q]); return m;}
        int n=g-d; return t[n<0?0:n>W2-1?W2-1:n]; };
    bool ch=true; while(ch){ ch=false; for(int u=LO;u<Y;u++){ unsigned char*t=T[u-LO]; int suf[W2+1],prf[W2+1]; 
        if(u==LO){suf[W2]=30;for(int k=W2-1;k>=0;k--)suf[k]=min(suf[k+1],(int)T[0][k]);}
        if(u==Y-2){prf[0]=30;for(int k=0;k<W2;k++)prf[k+1]=min(prf[k],(int)T[Y-1-LO][k]);}
        for(int g=0;g<W2;g++){ int v=30; if(u==L&&g==C+1)v=0;
          if(u-1>=LO)v=min(v,step(g,u-1));
          if(u!=Y-1&&u+1<=mh)v=min(v,(Z>>(u+1-LO)&1)+step(g,u+1));
          if(u==LO&&LO<=mh){ int n=g+(L+1-LO)+(L-LO); n=g==0?0:min(n,W2-1); v=min(v,(Z&1)+suf[n]); } // 深い束: 残りは g+(L+1−LO)+(L−LO) 以上の何でも
          if(u==Y-2&&mh>=Y){ int n=g-(Y-1-L); n=g==W2-1?W2-1:max(n,0); v=min(v,(Z>>(Y-1-LO)&1)+prf[n+1]); } // 高い束: 残りは減るだけ
          if(v<t[g]){t[g]=v;ch=true;} } } } } }
