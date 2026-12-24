// 6本の帰着で、各不等式の仮定をどこまで強めてよいか（= 示すことをどこまで弱められるか）。
// ビット i−1 = [p−i ∈ S]、p は最高の送り手。x = p−g。禁止に足す候補: 間の高さと、x−1, x−2, x−3
#include "pack.hpp"
struct Named{ string n; int g; Ineq q; };
int main(int argc,char**argv){ int K=7;
 vector<Named> F={ {"S",0,{0,0,5,3}},{"B1",1,{1,2,6,10}},{"B2",2,{2,0,7,8}},{"B3",3,{4,0,8,6}},{"B4",4,{8,0,9,6}},{"C",2,{3,0,7,15}} };
 if(argc>1){ F[1].q.v=8; F[5].q.v=14; F.push_back({"T013",3,{6,0,8,14}}); F.push_back({"T014",4,{12,0,9,12}}); }
 auto run=[&](bool w=false){ vector<Ineq> G; for(auto&f:F) G.push_back(f.q); return closure(G,2,K,w,3000000); };
 auto name=[&](int g,int i){ int o=g-i; return string("x")+(o>=0?"+":"")+to_string(o); };
 printf("base ok=%d\n",run().ok);
 puts("-- 1つだけ足す"); vector<pair<int,int>> good;
 for(size_t k=0;k<F.size();k++) for(int i=1;i<=F[k].g+3&&i<=K;i++){ unsigned b=1u<<(i-1); if((F[k].q.need|F[k].q.forb)&b) continue; F[k].q.forb|=b; auto r=run(true); F[k].q.forb&=~b; printf("%s: %s not in S -> %s",F[k].n.c_str(),name(F[k].g,i).c_str(),r.ok?"OK":"NG"); if(!r.ok){printf("  S={");for(int x:r.S)printf("%d ",x);printf("}");} else good.push_back({k,i}); puts(""); }
 puts("-- 順に足していく（間の高さ → x-1 → x-2 → x-3）"); 
 stable_sort(good.begin(),good.end(),[&](auto a,auto b){ return max(0,a.second-F[a.first].g)<max(0,b.second-F[b.first].g); });
 for(auto [k,i]:good){ unsigned b=1u<<(i-1); F[k].q.forb|=b; auto r=run(); if(!r.ok) F[k].q.forb&=~b; else printf("add %s: %s not in S (states %ld)\n",F[k].n.c_str(),name(F[k].g,i).c_str(),r.states); }
}
