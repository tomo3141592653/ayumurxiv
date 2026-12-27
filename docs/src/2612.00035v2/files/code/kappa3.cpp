// Third connected form factor kappa_3(beta+iT) of the Narain ensemble as a sum over Lagrangians.
// Lists ALL indecomposable primitive Lagrangians L of 3 tori with H_L(T) <= h:
//   H_L(T)^2 = |P(-T+ib)| |P(T+ib)|, so one of the two factors is <= h, and |P(x+ib)| is the covolume of L
//   (times b^{3/2}) in the metric sum_j b u_j^2 + (x_j u_j+v_j)^2/b. In rank 3 the successive minima form a
//   basis and their product is <= sqrt(2) covolume. A vector of L on a single torus makes L decomposable.
// usage: kappa3 beta c h < list of "T1 T2 T3";  c even.  output: T, Re, Im of kappa_3/(4(3b)^{-c}), min H, #L
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <set>
#include <array>
#include <algorithm>
#include <complex>
#include <numeric>
using namespace std; typedef complex<double> cd; typedef array<int,6> V6; typedef array<int,20> Pl;
struct W{V6 v; double q;};
static int om(const V6&a,const V6&b){int s=0;for(int j=0;j<3;j++)s+=a[2*j]*b[2*j+1]-a[2*j+1]*b[2*j];return s;}
static int det3(const V6&a,const V6&b,const V6&c,int i,int j,int k){
  return a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i]);}
int main(int argc,char**argv){
  double b=atof(argv[1]); int c=atoi(argv[2]); double h=atof(argv[3]); double T[3];
  bool dump=argc>4; double X=sqrt(2.)*h/pow(b,1.5);
  while(scanf("%lf %lf %lf",T,T+1,T+2)==3){
    set<Pl> seen; cd sum=0; double mn=1e9; long cnt=0; vector<double> Hs;
    for(int sg=-1;sg<=1;sg+=2){
      double x[3]={sg*T[0],sg*T[1],sg*T[2]};
      // shortest nonzero vector of each torus
      double m2[3];
      for(int j=0;j<3;j++){m2[j]=1/b;for(int u=1;u*u*b<1/b+1e-9;u++){double r=x[j]*u-round(x[j]*u);m2[j]=min(m2[j],b*u*u+r*r/b);}}
      double s[3]={m2[0],m2[1],m2[2]};sort(s,s+3);double l1=sqrt(s[0]+s[1]); // vectors live on >=2 tori
      double R=X/(l1*l1); double R2=R*R+1e-9;
      vector<W> L; vector<pair<array<int,2>,double>> t[3];
      for(int j=0;j<3;j++)for(int u=-(int)sqrt(R2/b)-1;u<=(int)sqrt(R2/b)+1;u++){
        double ce=-x[j]*u,rad=sqrt(R2*b)+1;for(int v=(int)floor(ce-rad);v<=(int)ceil(ce+rad);v++){double q=b*u*u+(v-ce)*(v-ce)/b;if(q<=R2)t[j].push_back({{u,v},q});}}
      for(auto&p:t[0])for(auto&q:t[1])if(p.second+q.second<=R2)for(auto&r:t[2]){double n=p.second+q.second+r.second;if(n>R2)continue;
        int z=(p.second==0)+(q.second==0)+(r.second==0);if(z>=2)continue;
        V6 v={p.first[0],p.first[1],q.first[0],q.first[1],r.first[0],r.first[1]};
        int f=0;while(!v[f])f++;if(v[f]<0)continue; L.push_back({v,sqrt(n)});}
      sort(L.begin(),L.end(),[](const W&a,const W&b){return a.q<b.q;});
      for(size_t i=0;i<L.size()&&L[i].q*L[i].q*L[i].q<=X+1e-9;i++)
       for(size_t j=i+1;j<L.size()&&L[i].q*L[j].q*L[j].q<=X+1e-9;j++){ if(om(L[i].v,L[j].v))continue;
        double lim=X/(L[i].q*L[j].q)+1e-9;
        for(size_t k=j+1;k<L.size()&&L[k].q<=lim;k++){ if(om(L[i].v,L[k].v)||om(L[j].v,L[k].v))continue;
          Pl p;int n=0,g=0;bool sp[3]={1,1,1};
          for(int a=0;a<6;a++)for(int d=a+1;d<6;d++)for(int e=d+1;e<6;e++){int m=det3(L[i].v,L[j].v,L[k].v,a,d,e);p[n++]=m;g=gcd(g,abs(m));
            if(m)for(int o=0;o<3;o++)if(a/2!=o&&d/2!=o&&e/2!=o)sp[o]=0;}
          if(g!=1||sp[0]||sp[1]||sp[2])continue;
          int f=0;while(!p[f])f++;if(p[f]<0)for(int&m:p)m=-m;
          if(!seen.insert(p).second)continue;
          auto P=[&](double s){cd M[3][3];const V6*r[3]={&L[i].v,&L[j].v,&L[k].v};
            for(int a=0;a<3;a++)for(int o=0;o<3;o++)M[a][o]=cd(s*T[o],b)*(double)(*r[a])[2*o]+(double)(*r[a])[2*o+1];
            return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);};
          cd A=P(-1),B=conj(P(1)); double H=sqrt(abs(A)*abs(B)); if(H>h)continue;
          cnt++;mn=min(mn,H);if(dump)Hs.push_back(H*H); sum+=pow(A*B/(9*b*b),-c/2);
        }}
    }
    sum/=4.; printf("%.6f %.6f %.6f %.8e %.8e %.8f %ld\n",T[0],T[1],T[2],sum.real(),sum.imag(),mn,cnt);
    if(dump){sort(Hs.begin(),Hs.end());for(size_t i=0;i<Hs.size();){size_t j=i;while(j<Hs.size()&&Hs[j]-Hs[i]<1e-6)j++;printf("  H^2=%.6f : %zu\n",Hs[i],j-i);i=j;}}
    fflush(stdout);
  }
}
