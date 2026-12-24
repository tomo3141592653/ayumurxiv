// 点検用: 払いの規則（v4_paper.md §2）から自分で書いた採点 + 語の乱数変形。既存の guide.py / anneal は見ずに書いた。
// 使い方: ./mut 種のファイル 反復 乱数の種 出力の頭 [最大長=500]
//   (a9)(q11): x−2,x,x+1 ∈ T1, x−1 ∉ T1 → Σ[x−5,x] ≥ 9, Σ[x−6,x] ≥ 11
//   (b10): x−3,x,x+1 ∈ T1, x−1,x−2 ∉ T1 → Σ[x−7,x] ≥ 10
// 破れがあれば VIOL と出す。出力 頭_a.txt / 頭_b.txt は hs guide の入力（x 語 払い）。
#include <bits/stdc++.h>
using namespace std;
const int OFF=2000;
struct Sc{ string w,k; vector<int> u; map<int,int> c; set<int> T1,T2; map<int,int> cp; };
static void score(const string&w0,Sc&S){
  string w=w0; int h=0,m=0; for(char ch:w){h+=ch=='+'?1:-1; m=max(m,h);} w+=string(m-h+12,'+');
  int n=w.size(); S.w=w; S.u.assign(n+1,0); for(int i=0;i<n;i++)S.u[i+1]=S.u[i]+(w[i]=='+'?1:-1);
  vector<long> P(n+1,0); for(int i=0;i<n;i++)P[i+1]=P[i]+S.u[i];
  static vector<int> at[2*OFF]; static int last[2*OFF]; for(int i=0;i<2*OFF;i++){at[i].clear(); last[i]=-1;}
  vector<int> ca(n,0),cb(n,0);
  for(int t=0;t<n;t++){ int q=S.u[t]; at[q+OFF].push_back(t);
    if(w[t]=='-'){ last[q+OFF]=t; continue; }
    int L=q-1; int s=-1; for(int x:at[L+OFF]) if(P[t]-P[x]-(long)L*(t-x)==-1){ s=x; break; }
    if(s<0) continue;
    if(last[q+1+OFF]>=0) ca[last[q+1+OFF]]++;
    else { int f=-1; for(int x:at[L+OFF]) if(x>=s&&w[x]=='-'){ f=x; break; } if(f<0){ fprintf(stderr,"B の下りが無い?\n"); exit(3);} cb[f]++; } }
  S.k.assign(n,'.'); S.c.clear(); S.T1.clear(); S.T2.clear(); S.cp.clear();
  for(int i=0;i<n;i++) if(w[i]=='-'){ int tot=ca[i]+cb[i]; if(ca[i]>1||cb[i]>1){fprintf(stderr,"二重の払い?\n");exit(3);} 
    S.k[i]=ca[i]&&cb[i]?'d':ca[i]?'a':cb[i]?'b':'u'; S.c[S.u[i]]+= tot==0?4:tot==1?1:0;
    if(tot==2){ if(i+1<n&&w[i+1]=='+') { if(S.T1.count(S.u[i])||S.T2.count(S.u[i])){fprintf(stderr,"D2 が2つ\n");exit(3);} S.T1.insert(S.u[i]); } else { if(S.T1.count(S.u[i])||S.T2.count(S.u[i])){fprintf(stderr,"D2 が2つ\n");exit(3);} S.T2.insert(S.u[i]); } } }
  for(auto&pr:S.c) S.cp[pr.first]=pr.second; for(int q:S.T2){ S.cp[q+1]-=2; }
  for(auto&pr:S.cp) if(pr.second<0){ fprintf(stderr,"c' < 0 ? h=%d %s\n",pr.first,w.c_str()); exit(3);} }
static int sum(Sc&S,int a,int b){ int s=0; for(int h=a;h<=b;h++){auto it=S.cp.find(h); if(it!=S.cp.end())s+=it->second;} return s; }
struct Inst{int x; int kind; int qmask;}; static bool lastRare=false; static int RARE=getenv("RARE")?atoi(getenv("RARE")):0; // kind 0: a/q、1: b
static long viol=0; static int mn[3]={999,999,999}; static string mw[3]; static map<int,long> qa,qb;
static int eval(Sc&S,vector<Inst>&out,bool rec){ out.clear(); auto in=[&](int h){return S.T1.count(h)>0;};
  for(int x:S.T1){ if(!in(x+1))continue;
    if(in(x-2)&&!in(x-1)){ int a=sum(S,x-5,x),q=sum(S,x-6,x); int qm=0; for(int d=1;d<=7;d++)if(S.T2.count(x-d))qm|=1<<d; out.push_back({x,0,qm});
      if(rec){ if(a<mn[0]){mn[0]=a;mw[0]=S.w;} if(q<mn[1]){mn[1]=q;mw[1]=S.w;} if(qa[qm]++<RARE)lastRare=true; if(a<9||q<11){viol++; printf("VIOL a/q x=%d a=%d q=%d %s\n",x,a,q,S.w.c_str());} } }
    if(in(x-3)&&!in(x-1)&&!in(x-2)){ int b=sum(S,x-7,x); int qm=0; for(int d=1;d<=8;d++)if(S.T2.count(x-d))qm|=1<<d; out.push_back({x,1,qm});
      if(rec){ if(b<mn[2]){mn[2]=b;mw[2]=S.w;} if(qb[qm]++<RARE)lastRare=true; if(b<10){viol++; printf("VIOL b x=%d b=%d %s\n",x,b,S.w.c_str());} } } }
  return out.size(); }
int main(int ac,char**av){ ifstream f(av[1]); long it=atol(av[2]); mt19937_64 rng(atol(av[3])); string head=av[4]; size_t ML=ac>5?atoi(av[5]):500;
  string all((istreambuf_iterator<char>(f)),istreambuf_iterator<char>()); vector<string> seeds; { string cur; for(char ch:all+" "){ if(ch=='+'||ch=='-')cur+=ch; else { if(cur.size()>=12)seeds.push_back(cur); cur.clear(); } } }
  sort(seeds.begin(),seeds.end()); seeds.erase(unique(seeds.begin(),seeds.end()),seeds.end());
  Sc S; vector<Inst> I; vector<string> pool; set<string> seen; FILE*fa=fopen((head+"_a.txt").c_str(),"w"),*fb=fopen((head+"_b.txt").c_str(),"w"); long na=0,nb=0;
  auto emit=[&](const string&w0){ score(w0,S); if(!eval(S,I,false))return false; if(!seen.insert(S.w).second)return true; lastRare=false; eval(S,I,true); if(RARE&&!lastRare)return rng()%20==0;
    for(auto&i:I){ if(i.kind==0){fprintf(fa,"%d %s %s\n",i.x,S.w.c_str(),S.k.c_str());na++;} else {fprintf(fb,"%d %s %s\n",i.x,S.w.c_str(),S.k.c_str());nb++;} } return true; };
  for(auto&s:seeds) if(emit(s)) pool.push_back(s);
  fprintf(stderr,"種 %zu 語、仮定に合う %zu 語\n",seeds.size(),pool.size()); if(pool.empty())return 1;
  for(long i=0;i<it;i++){ size_t pi=rng()%pool.size(); string w=pool[pi]; int nm=1+rng()%3;
    for(int m=0;m<nm;m++){ int op=rng()%6; size_t p=rng()%w.size();
      if(op==0) w[p]=w[p]=='+'?'-':'+'; else if(op==1) w.insert(w.begin()+p,rng()%2?'+':'-'); else if(op==2&&w.size()>14) w.erase(w.begin()+p);
      else if(op==3&&p+1<w.size()) swap(w[p],w[p+1]); else if(op==4){ size_t l=1+rng()%6; if(p+l<=w.size()) w.insert(p,w.substr(p,l)); } else if(op==5){ size_t l=1+rng()%6; if(p+l<w.size()&&w.size()-l>14) w.erase(p,l); } }
    if(w.size()>ML||w.size()<12)continue; if(emit(w)){ if(pool.size()<200000)pool.push_back(w); else pool[rng()%pool.size()]=w; if(RARE&&lastRare)for(int r=0;r<5;r++)pool.push_back(w); } }
  fprintf(stderr,"語 %zu、組 a/q %ld、b %ld、破れ %ld、最小 a9=%d q11=%d b10=%d\n",seen.size(),na,nb,viol,mn[0],mn[1],mn[2]);
  for(int j=0;j<3;j++)fprintf(stderr,"最小の語 %d: %s\n",j,mw[j].c_str());
  fprintf(stderr,"a/q の T2 の形（ビット d = x−d ∈ T2）の種類 %zu、うち x−1 ∈ T2: ",qa.size()); long c1=0,ct=0; for(auto&p:qa){ct+=p.second; if(p.first&2)c1+=p.second;} fprintf(stderr,"%ld / %ld\n",c1,ct);
  c1=ct=0; long c2=0,c12=0; for(auto&p:qb){ct+=p.second; if(p.first&2)c1+=p.second; if(p.first&4)c2+=p.second; if((p.first&6)==6)c12++;} fprintf(stderr,"b の T2 の形の種類 %zu、x−1 ∈ T2 %ld、x−2 ∈ T2 %ld、両方 %ld / %ld\n",qb.size(),c1,c2,c12,ct);
  return viol>0; }
