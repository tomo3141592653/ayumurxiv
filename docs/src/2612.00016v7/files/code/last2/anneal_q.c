// last2: b1/anneal_b1.c から。x-2,x,x+1 ∈ T_1、x-1 ∉ T_1 で [x-LOW,x] の c' の和を小さくする（LOW=6 が q11、5 が a9）。QUAD=1 で x-4 ∈ T_1 も
// (B_1°) の反例探し（b2/anneal_b2.c の g=1 版）。
// x, x+1 ∈ T_1、x−1 ∉ T_1、T_2 ∩ [x−6, x−1] − x がちょうど Q の組で Σ_{x−5}^{x} c′ を小さくする。
// 使い方: ./anneal_b1 "-4,-1" seed 反復数 温度 最大長 [種の語のファイル]（環境変数 ORD=M・O・R で送り手の順を指定。M: d_x < f_{x+2} < d_y、O: d_x < d_y < f_{x+2}、R: d_y < d_x）   Q が "-" なら空、"*" なら空でない任意
// 出力は (値 Q x 語)。採点は b2/common.py と突き合わせる（check_words.py）。
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 700
#define OFF 400
static int u[MX+2]; static long P[MX+2]; static int cnt[MX];
static char W[MX+2]; static int c[2*OFF], t1[2*OFF], t2[2*OFF], hi, lo;
static int Qon[9], anyQ, ORD, LOW=6, QUAD;
static int nxt[MX+2], headh[2*OFF]; // 高さごとの時刻の並び（新しい順）
static unsigned long long rs; static unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>16);} static double rd(){return rnd()/4294967296.0;}
static int bestx; static int bestq;
static int score(const char*w,int n0){
  int n=n0,h=0,m=0; for(int i=0;i<n0;i++){h+=w[i]=='+'?1:-1; if(h>m)m=h;} int pad=m-h+12; if(n+pad>MX) return 9999;
  memcpy(W,w,n0); memset(W+n0,'+',pad); n+=pad;
  u[0]=0;P[0]=0; lo=hi=0; for(int i=0;i<n;i++){P[i+1]=P[i]+u[i];u[i+1]=u[i]+(W[i]=='+'?1:-1); if(u[i+1]<lo)lo=u[i+1]; if(u[i+1]>hi)hi=u[i+1];}
  if(lo<-OFF+15||hi>OFF-15) return 9999;
  for(int k=lo-10;k<=hi+10;k++){headh[k+OFF]=-1;c[k+OFF]=t1[k+OFF]=t2[k+OFF]=0;}
  static int last[2*OFF]; for(int k=lo-10;k<=hi+10;k++) last[k+OFF]=-1;
  memset(cnt,0,sizeof(int)*n);
  for(int t=0;t<n;t++){ nxt[t]=headh[u[t]+OFF]; headh[u[t]+OFF]=t;
    if(W[t]=='+'){int q=u[t],hh=q-1; long key=P[t]-(long)t*hh+1; int s=-1; for(int a=headh[hh+OFF];a>=0;a=nxt[a]) if(P[a]-(long)a*hh==key) s=a;
      if(s>=0){ int a=last[q+1+OFF]; if(a>=0) cnt[a]++; else {int b=-1; for(int j=headh[hh+OFF];j>=0&&j>=s;j=nxt[j]) if(W[j]=='-') b=j; if(b>=0) cnt[b]++; } } }
    else last[u[t]+OFF]=t; }
  for(int t=0;t<n;t++) if(W[t]=='-'){ c[u[t]+OFF]+=cnt[t]==0?4:cnt[t]==1?1:0; if(cnt[t]>=2){ if(W[t+1]=='+') t1[u[t]+OFF]=t+1; else t2[u[t]+OFF]=1; } }
  int best=9999;
  for(int x=lo;x<=hi-1;x++){ int k=x+OFF; int miss=!t1[k]+!t1[k+1]+!!t1[k-1]+!t1[k-2]+(QUAD&&!t1[k-4]); int qm=0; if(ORD&&t1[k]&&t1[k+1]){ int f2=0; while(u[f2]!=x+2)f2++; char o=t1[k+1]<t1[k]?'R':t1[k+1]-1<f2?'O':'M'; miss+=o!=ORD; }
    if(k-LOW-3<0) continue;
    if(anyQ){for(int j=0;j<6;j++) if(t2[k+j-6])qm|=1<<j;}
    else for(int j=-1;j<6;j++){ if(Qon[j+1]&&!t2[k+j-6])miss++; if(j>=0&&t2[k+j-6])qm|=1<<j; } /* last2: 挙げた高さが T_2 に入ることだけを求める（−7 から） */
    int s; if(miss) s=60+15*miss; else { s=0; for(int g=-LOW;g<=0;g++) s+=c[k+g]-2*t2[k+g-1]; if(s>59)s=59+ (s-59)/20; if(s>74)s=74; }
    if(s<best){best=s;bestx=x;bestq=qm;} }
  return best; }
int main(int ac,char**av){ rs=88172645463325252ULL^(strtoull(av[2],0,10)*0x9E3779B97F4A7C15ULL); for(int i=0;i<20;i++)rnd();
  if(av[1][0]=='*')anyQ=1; else if(strcmp(av[1],"-")){ char b[99]; strcpy(b,av[1]); for(char*p=strtok(b,",");p;p=strtok(0,","))Qon[atoi(p)+7]=1; }
  long N=atol(av[3]); double T0=atof(av[4]); int ML=atoi(av[5]); if(getenv("LOW"))LOW=atoi(getenv("LOW")); if(getenv("QUAD"))QUAD=1; if(getenv("ORD"))ORD=getenv("ORD")[0]; static char w[MX+9],v[MX+9]; int n=0;
  static char seeds[6000][MX]; int ns=0;
  if(ac>6){FILE*f=fopen(av[6],"r"); static char L[20000]; while(fgets(L,sizeof L,f)&&ns<6000){int l=strcspn(L,"\n"); L[l]=0; char*p=strrchr(L,' '); p=p?p+1:L; l=strlen(p); if(l<12||l>ML||strspn(p,"+-")!=(size_t)l)continue; int s=score(p,l); if(s<80){strcpy(seeds[ns++],p);} } fclose(f);}
  if(ns){strcpy(w,seeds[rnd()%ns]); n=strlen(w);} else { n=60+rnd()%(ML-80); for(int i=0;i<n;i++) w[i]=rnd()%3?'+':'-'; if(n>ML)n=ML; }
  int s=score(w,n),g=9999;
  for(long it=0;it<N;it++){ double T=T0*(1-(double)it/N); if(T<0.25)T=0.25; int m=n; memcpy(v,w,n); int kk=1+(rnd()%4==0);
    while(kk--){ double r=rd(); if(m<14)r=0.7; 
     if(r<0.3){int i=rnd()%m; v[i]=v[i]=='+'?'-':'+';}
     else if(r<0.45){int i=rnd()%(m-1); memmove(v+i,v+i+2,m-i-2); m-=2;}
     else if(r<0.62){int i=rnd()%(m+1); memmove(v+i+2,v+i,m-i); int z=rnd()%4; v[i]=z&1?'+':'-'; v[i+1]=z&2?'+':'-'; m+=2;}
     else if(r<0.85){int i=rnd()%(m-1); char a=v[i];v[i]=v[i+1];v[i+1]=a;}
     else if(r<0.93){int l=2+rnd()%12,i=rnd()%m; if(i+l>m)continue; int j=rnd()%(m+1); static char b[32]; memcpy(b,v+i,l); memmove(v+j+l,v+j,m-j); memcpy(v+j,b,l); m+=l;}
     else {int l=2+rnd()%12,i=rnd()%m; if(i+l>m||m-l<14)continue; memmove(v+i,v+i+l,m-i-l); m-=l;} if(m>ML)break; }
    if(m>ML)continue; int sv=score(v,m);
    if(sv<=s||rd()<exp((s-sv)/T)){memcpy(w,v,m);n=m;s=sv; if(s<g&&s<60){g=s; score(w,n); printf("%d Q=",s); int f=0; for(int j=0;j<6;j++)if(bestq>>j&1){printf(f?",%d":"%d",j-6);f=1;} printf(" x=%d %.*s\n",bestx,n,w); fflush(stdout);} } }
  fprintf(stderr,"Q=%s seed=%s min=%d\n",av[1],av[2],g); }
