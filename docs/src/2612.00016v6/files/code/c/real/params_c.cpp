// hs の道筋（右から左の文字列）を読み、束の大きさ（高い束 p,q / a、深い束 (j,b)）を小さい方から全部試して、
// 高さ x−3 以上の下りの払い（証人の高さ ≥ x−5）と B の窓が印どおりになる組を出す。x−4, x−5 の下りの A の証人は道筋の外（もっと左の深い所）にあるので見ない。
// ./params "道筋" Y pmax jmax bmax 出力の数
#include <bits/stdc++.h>
using namespace std; struct Ev{int h;char k;int j,b;}; // h=99: 深い束
int main(int ac,char**av){ stringstream ss(av[1]); int Y=atoi(av[2]),pm=atoi(av[3]),jm=atoi(av[4]),bm=atoi(av[5]),lim=atoi(av[6]); vector<string> tk; string s; while(ss>>s){if(s=="|")break;tk.push_back(s);}
  struct Pr{int kind;}; vector<int> kinds; // 0: 0..pm、1: 1..pm、2: 深い束
  for(auto&t:tk){ if(t=="y")kinds.push_back(0); else if(t[0]=='^'){ if(t[1]=='m'){kinds.push_back(0);kinds.push_back(0);} else if(t[1]=='t'||t[1]=='T'){puts("未対応");return 1;} else kinds.push_back(1);} else if(t=="[~]")kinds.push_back(2); else if(t=="yT"){kinds.push_back(0);kinds.push_back(1);kinds.push_back(0);} else if(t=="yt"){puts("未対応");return 1;} }
  vector<int> cs; if(getenv("C")){stringstream q(getenv("C"));string a;while(getline(q,a,','))cs.push_back(stoi(a));}
  vector<pair<int,int>> bl; for(int b=1;b<=bm;b++)for(int j=1;j<=jm&&j<=b;j++)if(j*j>=b&&(b-j)%2==0)bl.push_back({j,b}); int found=0; static map<string,long> why; static string lab; static map<string,string> ex; long tried=0; vector<int> v(kinds.size());
  auto test=[&](){ tried++; lab=""; vector<Ev> e; size_t k=0; auto P=[&](int h,char c=0){e.push_back({h,c,0,0});};
    for(auto&t:tk){ if(t=="y"){P(Y-1);P(Y,'Y');P(Y-1);for(int i=0;i<v[k];i++){P(Y);P(Y-1);}k++;} else if(t=="yT"){P(Y-1);P(Y,'Y');for(int i=0;i<v[k];i++){P(Y-1);P(Y);}for(int i=0;i<v[k+1];i++){P(Y+1);P(Y);}for(int i=0;i<v[k+2];i++){P(Y-1);P(Y);}P(Y-1);k+=3;} else if(t=="y'")P(Y-2); 
      else if(t[0]=='^'){ if(t[1]=='m'){P(Y-1,t.back());for(int i=0;i<v[k];i++){P(Y);P(Y-1);}P(Y,'Y');P(Y-1);for(int i=0;i<v[k+1];i++){P(Y);P(Y-1);}k+=2;} else {P(Y-1,t.back());for(int i=0;i<v[k];i++){P(Y);P(Y-1);}k++;} }
      else if(t=="[~]"){auto x=bl[v[k++]];e.push_back({99,0,x.first,x.second});} else if(t=="[1]")e.push_back({99,0,1,1}); else if(t==".")P(-6); else {char c=isalpha(t.back())?t.back():0; P(atoi(t.c_str()),c);} }
    reverse(e.begin(),e.end()); int n=e.size(); auto H=[&](int i){return e[i].h==99?-6:e[i].h;}; 
    auto pre=[&](int L){vector<long> S(n+1,0); for(int i=0;i<n;i++)S[i+1]=S[i]+(e[i].h==99?-(long)e[i].b-(long)(L+6)*(2*e[i].j+1):e[i].h-L); return S;};
    static map<int,vector<long>> PS; PS.clear(); for(int L=-5;L<=Y-1;L++)PS[L]=pre(L);
    for(int i=0;i<n;i++){char k=e[i].k;if(!k)continue; int h=e[i].h; int r=-1; for(int j=i+1;j<n-0;j++)if(H(j)==h-1&&(j+1==n||H(j+1)==h)){r=j;break;} if(r<0){lab+=" 戻り"+to_string(h);continue;}
      if(h-2>=-5){auto&S=PS[h-2]; bool w=false; for(int a=0;a<r&&!w;a++)if(e[a].h==h-2&&S[r]-S[a]==-1)w=true; if(w!=(k=='a'||k=='d'||k=='Y'))lab+=" A"+to_string(h)+k+"@"+to_string(i-n);}
      if(k=='d'||k=='b'||k=='u'||k=='a'){ int r2=-1; for(int j=0;j+1<n;j++)if(H(j)==h+1&&H(j+1)==h+2){r2=j;break;} if(r2<0){continue;} if(i>r2){if(k=='d'||k=='b')lab+=" Bの後"+to_string(h);continue;} auto&S=PS[h]; int sg=-1; for(int a=0;a<r2;a++)if(e[a].h==h&&S[r2]-S[a]==-1){sg=a;break;} bool B=false; if(sg>=0){int f=sg; while(f<n&&!(e[f].h==h&&e[f].k))f++; B=f==i;} if(B!=(k=='d'||k=='b'))lab+=" B"+to_string(h)+k; } }
    if(lab.empty())return true; if(count(lab.begin(),lab.end(),' ')<=2){ string g; for(size_t i=0;i<lab.size();i++){if(lab[i]=='@'){while(i<lab.size()&&lab[i]!=' ')i++; if(i>=lab.size())break;} g+=lab[i];} if(!why[g]++){string e;for(size_t a=0;a<v.size();a++)e+=kinds[a]==2?" ("+to_string(bl[v[a]].first)+","+to_string(bl[v[a]].second)+")":" "+to_string(v[a]);ex[g]=e;} } return false; };
  int mx=pm+bl.size()+pm; for(int tot=0;tot<=mx&&found<lim;tot++){ function<void(size_t,int)> rec=[&](size_t i,int rem){ if(found>=lim)return; if(i==kinds.size()){ if(rem==0&&test()){found++; printf("解:"); for(size_t a=0;a<v.size();a++)if(kinds[a]==2)printf(" (j%d,b%d)",bl[v[a]].first,bl[v[a]].second);else printf(" %d",v[a]); puts("");fflush(stdout);} return;} int lo=kinds[i]==1?1:0,hi=kinds[i]==2?(int)bl.size()-1:pm; int di=0; for(size_t a=0;a<i;a++)di+=kinds[a]==2; bool dp=kinds[i]==2; for(int x=lo;x<=hi&&(dp||x-lo<=rem);x++){ if(dp&&di<(int)cs.size()&&2*bl[x].first+bl[x].second!=cs[di])continue; v[i]=x;rec(i+1,rem-(dp?0:x-lo));} }; rec(0,tot); }
  for(auto&w:why)printf("外れ%s : %ld 組、例%s\n",w.first.c_str(),w.second,ex[w.first].c_str());
  printf("試した %ld 解 %d\n",tried,found); }
