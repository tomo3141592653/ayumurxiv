// Narain 格子を p 進のラグランジアン（w = B n mod p, B 反対称一様）で標本し、
// Delta(y) = log E Theta(iy) - E log Theta(iy) を E[ X/m - 1 - log(X/m) ] で測る（m は厳密値）。
// 素数 p は環境変数 P（既定 10007）。最後の欄は log m - E log X をそのまま平均したもの。
// usage: ./sample c nsamp seed R2 u1 u2 ...   (y = e^u, u>=0)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef long double ld; typedef vector<vector<double>> M;
int n; 
static double dot(const vector<double>&a,const vector<double>&b){double s=0;for(int i=0;i<n;i++)s+=a[i]*b[i];return s;}
static void gso(M&b,M&mu,vector<double>&B){M s=b;for(int i=0;i<n;i++){s[i]=b[i];for(int j=0;j<i;j++){mu[i][j]=dot(b[i],s[j])/B[j];for(int k=0;k<n;k++)s[i][k]-=mu[i][j]*s[j][k];}B[i]=dot(s[i],s[i]);}}
static void lll(M&b,M&mu,vector<double>&B){gso(b,mu,B);int k=1;while(k<n){for(int j=k-1;j>=0;j--){double q=round(mu[k][j]);if(q!=0){for(int t=0;t<n;t++)b[k][t]-=q*b[j][t];for(int t=0;t<j;t++)mu[k][t]-=q*mu[j][t];mu[k][j]-=q;}}
  if(B[k]>=(0.99-mu[k][k-1]*mu[k][k-1])*B[k-1])k++;else{swap(b[k],b[k-1]);gso(b,mu,B);k=max(k-1,1);}}gso(b,mu,B);}
static vector<double> ys; static vector<double> acc; static double R2; static M mu; static vector<double> B; static vector<double> x;
static void en(int k,double r,bool zero){ // 半分だけ数える（最上位の非零係数が正）
  if(k<0){if(!zero)for(size_t a=0;a<ys.size();a++)acc[a]+=2*exp(-M_PI*ys[a]*r);return;}
  double c=0;for(int i=k+1;i<n;i++)c-=x[i]*mu[i][k];
  double w=sqrt(max(0.0,(R2-r)/B[k]));long lo=ceil(c-w),hi=floor(c+w);if(zero)lo=max(lo,0L);
  for(long v=lo;v<=hi;v++){double d=v-c,rr=r+d*d*B[k];if(rr<=R2){x[k]=v;en(k-1,rr,zero&&v==0);}}x[k]=0;}
static double zeta(double s){double z=0;for(int k=1;k<200000;k++)z+=pow(k,-s);return z;}
static double mean(int c,double y){double s=0;for(int a=-400;a<=400;a++)for(int d=-400;d<=400;d++)if(a||d)s+=pow(a*a*y*y+d*d,-c/2.0);return s/(2*zeta(c));}
int main(int ac,char**av){int c=atoi(av[1]);long N=atol(av[2]);mt19937_64 g(atol(av[3]));R2=atof(av[4]);n=2*c;for(int i=5;i<ac;i++)ys.push_back(exp(atof(av[i])));
  const long p=getenv("P")?atol(getenv("P")):10007;size_t K=ys.size();vector<double> m(K),tail(K),s0(K),s1(K),s2(K),v(K),l1(K),l2(K);
  double Vn=pow(M_PI,c)/tgamma(c+1);
  for(size_t a=0;a<K;a++){m[a]=mean(c,ys[a]);// 打ち切りの外の平均 = ∫_{r2>R2} e^{-pi y r2} dV
    double t=0,h=0.001;for(double r=R2+h/2;r<R2+30;r+=h)t+=exp(-M_PI*ys[a]*r)*c*Vn*pow(r,c-1)*h;tail[a]=t;}
  mu=M(n,vector<double>(n));B.assign(n,0);x.assign(n,0);uniform_int_distribution<long>U(0,p-1);double q=1/sqrt((double)p);
  for(long it=0;it<N;it++){M b(n,vector<double>(n,0));for(int i=0;i<c;i++){b[i][i]=q;b[c+i][c+i]=p*q;}
    for(int i=0;i<c;i++)for(int j=0;j<i;j++){long e=U(g);if(e>p/2)e-=p;b[i][c+j]=e*q;b[j][c+i]=-e*q;}
    lll(b,mu,B);acc.assign(K,0);en(n-1,0,true);
    for(size_t a=0;a<K;a++){double X=1+acc[a]+tail[a];double z=X/m[a],D=z-1-log(z);s0[a]+=X;v[a]+=(X-m[a])*(X-m[a]);s1[a]+=D;s2[a]+=D*D;double g=log(m[a]/X);l1[a]+=g;l2[a]+=g*g;}}
  for(size_t a=0;a<K;a++){double u=log(ys[a]),mx=s0[a]/N,V=v[a]/N,D=s1[a]/N,e=sqrt((s2[a]/N-D*D)/N);
    double Vf=2*pow(2*ys[a],-c)+2*pow(1+ys[a]*ys[a],-c),pr=pow(2,-c)*(1+pow(cosh(u),-c))/(4*pow(cosh(c*u/2),2));
    printf("c=%d cu=%.2f m=%.5f mean=%.5f+-%.5f V/Vlead=%.4f 2^c*Delta=%.5f+-%.5f pred=%.5f ratio=%.4f+-%.4f  2^c*(log m-E log X)=%.4f+-%.4f\n",c,c*u,m[a],mx,sqrt(V/N),V/Vf,pow(2,c)*D,pow(2,c)*e,pow(2,c)*pr,D/pr,e/pr,pow(2,c)*l1[a]/N,pow(2,c)*sqrt((l2[a]/N-l1[a]/N*l1[a]/N)/N));}
}
