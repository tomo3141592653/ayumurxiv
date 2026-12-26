// 示せた値で M(S) ≥ 2|S| が全部の有限 S ≠ ∅ で出るか（v4_paper.md §5.3 の閉包）。状態の閉包は ../v4solve/pack.hpp。g++ -O2 -std=c++17 closure.cpp -o closure
// 不等式 = (いる, いない, 長さ, 値)。p = 一番上の送り手、ビット i−1 は p−i ∈ S、区間は [p−長さ, p−1]
// 組 1（本命）: b10 = x−3, x, x+1 ∈ S、x−1, x−2 ∉ S で [x−7, x] ≥ 10。組 2: b9 = 同じ仮定で [x−5, x] ≥ 9。どちらも q11 は x−4 を問わない広い形と、x−4 ∈ S も仮定する狭い形
#include "../v4solve/pack.hpp"
typedef vector<Ineq> V; static vector<string> nm;
static V base(bool b10,bool quad){ nm={"S","B1o","B2","B2L","B3","B4","C","f","a9","q11",b10?"b10":"b9"};
  return {{0,0,5,3},{1,2,6,8},{2,5,7,8},{6,1,7,8},{4,11,8,6},{8,7,9,6},{3,0,7,14},{7,0,6,12},{5,2,6,9},{quad?21u:5u,2,7,11},b10?Ineq{9,6,8,10}:Ineq{9,6,6,9}}; }
static void show(string t,const V&G){ Res r=closure(G,2,6,true); printf("%s: %s 状態 %ld",t.c_str(),r.ok?"成り立つ":"破れる",r.states); if(r.ok)printf(" 最小 %d",r.M); else {printf(" S={");for(int x:r.S)printf("%d ",x);printf("}");} puts(""); }
int main(){ for(int b=1;b>=0;b--)for(int q=0;q<2;q++){ V G=base(b,q); printf("== %s、q11 は%s\n",b?"b10":"b9",q?"狭い形":"広い形"); show("全部",G);
  for(size_t i=0;i<G.size();i++){ V H=G; H[i].v--; show(nm[i]+" を "+to_string(H[i].v)+" に下げる",H); V D=G; D.erase(D.begin()+i); show(nm[i]+" を外す",D);} } }
