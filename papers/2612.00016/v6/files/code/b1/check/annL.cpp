// 順序 R・x−1 ∈ T_2（できれば d_x の直前が x−1）の語を探す
#include <bits/stdc++.h>
using namespace std; mt19937 g;
struct Res{double s;int x;bool hit,a0;string k;string w;};
Res ev(string w){ int h=0,m=0;for(char c:w){h+=c=='+'?1:-1;m=max(m,h);} w+=string(m-h+12,'+'); int n=w.size(); vector<int>u(n+1),P(n+1);for(int i=0;i<n;i++)u[i+1]=u[i]+(w[i]=='+'?1:-1),P[i+1]=P[i]+u[i];
 vector<char>A(n),Bb(n); map<int,vector<int>>at; map<int,int>last; for(int t=0;t<n;t++){at[u[t]].push_back(t); if(w[t]=='-'){last[u[t]]=t;continue;} int L=u[t]-1,s=-1; for(int c:at[L])if(P[t]-P[c]-L*(t-c)==-1){s=c;break;} if(s<0)continue; auto it=last.find(u[t]+1); if(it!=last.end())A[it->second]=1; else {int i=s;while(!(u[i]==L&&w[i]=='-'))i++;Bb[i]=1;}}
 map<int,array<int,3>> d; // 高さ → (B の下り, A も, 型 I)
 for(int i=0;i<n;i++)if(Bb[i])d[u[i]]={i,A[i],w[i+1]=='+'};
 Res r{-1,0,false,false,"",w}; for(auto&p:d){int x=p.first; auto Y=d.find(x+1),Z=d.find(x-1); if(Y==d.end())continue; auto a=p.second,b=Y->second; double s=3*a[1]+3*a[2]+3*b[1]+3*b[2]; bool R=b[0]>a[0]&&Z!=d.end()&&Z->second[0]>a[0]; s+=4*R; bool a0=a[0]>0&&u[a[0]-1]==x-1; bool z=false; if(Z!=d.end()){auto c=Z->second; s+=2+3*c[1]+3*!c[2]; z=c[1]&&!c[2];}  bool hit=a[1]&&a[2]&&b[1]&&b[2]&&R&&z; if(hit)s+=5; if(s>r.s||(hit&&!r.hit)){r.s=s;r.x=x;r.hit=hit;r.a0=a0;} }
 r.s-=n*0.004; if(r.hit){for(int i=0;i<n;i++)r.k+=w[i]=='+'?'.':"uabd"[A[i]+2*Bb[i]];} return r;}
int main(int c,char**v){ g.seed(atoi(v[1])); double T=atof(v[2]); vector<string>ws;string s;while(cin>>s)if(s.size()>20&&s.size()<250)ws.push_back(s); auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}; set<string> out; long hits=0,h0=0; double bestever=0;
 while(el()<T){ string w=ws[g()%ws.size()]; Res r=ev(w); int st=0; double temp=1.0; for(int it=0;it<12000&&st<4000&&el()<T;it++){ temp=1.0*(1-it/12000.0)+0.05; string q=w; int k=1+g()%3; while(k--&&q.size()>12){int p=g()%q.size(); switch(g()%5){case 0:q[p]^='+'^'-';break;case 1:q.erase(p,1+g()%3);break;case 2:q.insert(p,g()%2?"+-":"-+");break;case 3:q.insert(p,1,"+-"[g()%2]);break;default:{int z=g()%q.size(),l=1+g()%8;q.insert(p,q.substr(z,l));}}} if(q.size()>300)continue; Res e=ev(q); if(e.s>=r.s||exp((e.s-r.s)/temp)*4294967296.0>g()){ if(e.s>r.s)st=0; w=q;r=e; } else st++; bestever=max(bestever,r.s);
   if(e.hit&&out.insert(e.w+to_string(e.x)).second){hits++;h0+=e.a0; if(hits<200000)printf("%d %s %s\n",e.x,e.w.c_str(),e.k.c_str());} } }
 fprintf(stderr,"hits %ld a0 %ld best %.1f\n",hits,h0,bestever);}
