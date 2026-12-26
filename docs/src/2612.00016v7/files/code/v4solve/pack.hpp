// 区間不等式の族から「M(S) ≥ θ|S|（全部の有限 S）」が出るかを、状態の閉包で決める。dp_closure.py とは別に書いた。
// 不等式 = (いる形 need, いない形 forb, 長さ len, 値 v)。最高の送り手 p から見て、ビット i−1 は p−i ∈ S。区間は [p−len, p−1]。
#pragma once
#include <bits/stdc++.h>
using namespace std;
struct Ineq { unsigned need, forb; int len, v; };
struct Res { bool ok; long states; vector<int> S; int M, dem; };
struct St { array<short,16> d; unsigned m; bool operator==(const St&o) const { return m==o.m && d==o.d; } };
struct H { size_t operator()(const St&s) const { uint64_t h=s.m*0x9E3779B97F4A7C15ull; for(short x: s.d){h^=(uint16_t)x; h*=0x100000001b3ull; h^=h>>29;} return h; } };
// theta は整数（値と一緒に den 倍しておく）。K = 覚えるビット数
inline Res closure(const vector<Ineq>&F, int theta, int K, bool want=false, long cap=20000000) {
  int Lm=0; for(auto&f:F) Lm=max(Lm,f.len);   // 使うのは Q(p-1-len)-Q(p-2), len ≤ Lm
  unordered_map<St,int,H> id; vector<St> st; vector<int> best, par; vector<char> pa;
  deque<int> q; St s0; s0.d.fill(0); s0.m=0; id[s0]=0; st.push_back(s0); best.push_back(0); par.push_back(-1); pa.push_back(0); q.push_back(0);
  auto path=[&](int i,int a){ vector<int> b; b.push_back(a); while(par[i]>=0){b.push_back(pa[i]); i=par[i];} reverse(b.begin(),b.end()); vector<int> S; for(size_t j=0;j<b.size();j++) if(b[j]) S.push_back(j); int o=S.empty()?0:S[0]; for(int&x:S)x-=o; return S; };
  while(!q.empty()) { int i=q.front(); q.pop_front(); St s=st[i]; int b0=best[i];
    for(int a=0;a<2;a++) { int D=0; if(a) for(auto&f:F) if((s.m&f.need)==f.need && !(s.m&f.forb)) D=max(D,s.d[f.len-1]+f.v);
      int v=b0+D-theta*a;
      if(v<0) { Res r{false,(long)st.size(),{},0,0}; if(want) r.S=path(i,a); r.dem=v; return r; }
      St n; n.d.fill(0); n.m=((s.m<<1)|a)&((1u<<K)-1); for(int j=1;j<Lm;j++) n.d[j]=s.d[j-1]-D;
      auto it=id.find(n);
      if(it==id.end()) { int k=st.size(); if(k>cap) return Res{false,-1,{},0,0}; id[n]=k; st.push_back(n); best.push_back(v); par.push_back(i); pa.push_back(a); q.push_back(k); }
      else if(v<best[it->second]) { int k=it->second; best[k]=v; par[k]=i; pa[k]=a; q.push_back(k); } } }
  return Res{true,(long)st.size(),{},*min_element(best.begin(),best.end()),0};
}
// 値の順: s b1 b2 b3 b4 c t013 t014（値 ≤ 0 は「使わない」）
inline vector<Ineq> fam(const array<int,8>&v,int den=1){ vector<Ineq> F; auto A=[&](unsigned n,unsigned f,int l,int x){ if(x>0) F.push_back({n,f,l,x*den}); };
  A(0,0,5,v[0]); A(1,2,6,v[1]); A(2,0,7,v[2]); A(4,0,8,v[3]); A(8,0,9,v[4]); A(3,0,7,v[5]); A(6,0,8,v[6]); A(12,0,9,v[7]); return F; }
