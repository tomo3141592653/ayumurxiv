// 点検用: 補題 TII の等式と、補題 W を語全体で読んだ形（どの q ∈ T_2 でも。LO−1 = x−6, x−7, x−8 の読み替えはこの q を選ぶだけ）を語で確かめる
//   c′(q+1) = (A−4) + m_out + 3D_0 + (1−D_2)
//   c′(q+1) ≥ p + 3D_0 + (1−D_2) + max(0, n−3, g−1)   p: f_{q+2} より後の q+1 からの下り、n: 前の下り、g: そのうち次も下り（深さ2以上の谷）
// 補題 AR の形: 窓の中のどの時刻 t′ ≥ σ についても Σ_{[t′,τ)} (q−u)^+ ≤ A なので、W = A で確かめれば足りる（等式から出る）
// 使い方: ./tii 語のファイル（1行に x 語 払い、2列目を使う） 最大行数
#define main mut_main
#include "mut.cpp"
#undef main
int main(int ac,char**av){ ifstream f(av[1]); long mx=atol(av[2]); string a,w,k; Sc S; long nq=0,bad=0,nw=0,tightW=0; set<string> seen;
  while(f>>a>>w>>k){ if(!seen.insert(w).second)continue; if(++nw>mx)break; while(w.size()&&w.back()=='+')w.pop_back(); score(w,S); int n=S.w.size(); const vector<int>&u=S.u;
    for(int q:S.T2){ int F=-1; for(int t=0;t<=n;t++)if(u[t]==q+2){F=t;break;} if(F<0){bad++;printf("f_{q+2} が無い\n");continue;} int tau=F-1; int sg=-1;
      for(int s=0;s<tau;s++)if(u[s]==q){ long x=0; for(int i=s;i<tau;i++)x+=u[i]-q; if(x==-1){sg=s;break;} } if(sg<0){bad++;printf("窓が無い\n");continue;}
      int A=0,mout=0,D0=0,D2=0,p=0,nn=0,g=0; for(int i=sg;i<tau;i++)A+=max(0,q-u[i]);
      for(int i=0;i<n;i++)if(S.w[i]=='-'&&u[i]==q+1){ if(i<sg||i>=tau)mout++; if(S.k[i]=='u')D0++; if(S.k[i]=='d')D2++; if(i>F)p++; else { nn++; if(S.w[i+1]=='-')g++; } }
      int cp=S.cp[q+1]; nq++; { static long hA[8]={0},hg[8]={0}; static bool reg=false; hA[min(A-4,7)]++; hg[min(g,7)]++; if(!reg){reg=true; atexit([](){ printf("A−4 の分布:"); for(int j=0;j<8;j++)printf(" %ld",hA[j]); printf("  g の分布:"); for(int j=0;j<8;j++)printf(" %ld",hg[j]); puts(""); });} } if(cp!=(A-4)+mout+3*D0+(1-D2)){bad++;printf("TII の等式が合わない q=%d %s\n",q,S.w.c_str());}
      int lw=p+3*D0+(1-D2)+max(0,max(nn-3,g-1)); if(cp<lw){bad++;printf("補題 W の形が破れる q=%d c'=%d 下限=%d %s\n",q,cp,lw,S.w.c_str());} if(cp==lw)tightW++; } }
  printf("語 %ld、T_2 の高さ %ld、破れ %ld、補題 W の形が等号 %ld\n",nw-1,nq,bad,tightW); return bad>0; }
