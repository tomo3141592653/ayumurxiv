// 状態を、これから先の探索に効く情報だけの標準の形にする。
// 効く式: P[h]（h > u）、証人の候補 in[h]（h > u）、請求、それらと変数でつながる方程式。変数は lb = 0 にずらし、値の決まった変数は代入し、
// 全部の式で係数が同じ変数は1つに足し合わせる（箱の制約しか無いので、和の動く範囲は区間のまま）。
static bool canon(St&S){ const int u=S.u; const bool six=Q[LO-1+OF]; const bool keepTop=S.top==2&&!S.bu[Y-1+OF]&&(REQ[Y-1+OF]||Q[Y-1+OF]);
  E*f[160]; int nf=0; bool isq[160];
  for(int h=LO+2;h<=Y+1;h++){int i=h+OF; bool live=h>u&&S.pv[i]&&(h==Y+1?keepTop:h<=S.maxh+2); if(!live){if(!(S.found>>(h-2+OF)&1)&&h>u)S.wa[h-2+OF]=0; S.pv[i]=false;S.ni[i]=0;S.iok[i]=false;S.P[i]=K0(0);continue;} f[nf]=&S.P[i];isq[nf++]=false;
    if(h>S.maxh||S.iok[i])S.ni[i]=0; if(h>S.maxh)S.iok[i]=false; int m=0; for(int k=0;k<S.ni[i];k++){long lo,hi; rng(S,S.in[i][k],lo,hi); if(lo>0||hi<0)continue; if(lo==0&&hi==0){S.iok[i]=true;m=0;break;} S.in[i][m++]=S.in[i][k];} S.ni[i]=m; for(int k=0;k<m;k++){f[nf]=&S.in[i][k];isq[nf++]=false;} }
  // 同じ高さ・同じ式の請求は1つでよい（B があれば B を残す）
  for(int a=0;a<S.nq;a++)for(int b=a+1;b<S.nq;b++)if(S.q[a].L==S.q[b].L&&!memcmp(&S.q[a].V,&S.q[b].V,sizeof(E))){S.q[a].B|=S.q[b].B;S.q[b]=S.q[--S.nq];b--;}
  for(int k=0;k<S.nq;k++){f[nf]=&S.q[k].V;isq[nf++]=false;}
  int n1=nf; bool use[NV]={0}; for(int i=0;i<S.nv;i++)for(int k=0;k<n1;k++)if(f[k]->v[i]){use[i]=true;break;}
  int nd=(six&&!S.nolem&&S.djn<=3)?S.djn:0; bool pt[NV]={0}; for(int k=0;k<nd;k++)for(int z=0;z<2;z++)use[S.djv[k]+z]=pt[S.djv[k]+z]=true;
  bool eu[NEQ]={0},chg=true; while(chg){chg=false; for(int e=0;e<S.ne;e++)if(!eu[e]){bool t=false; for(int i=0;i<S.nv;i++)if(S.eq[e].v[i]&&use[i])t=true; if(t){eu[e]=true;chg=true;for(int i=0;i<S.nv;i++)if(S.eq[e].v[i])use[i]=true;}}}
  int m=0; for(int e=0;e<S.ne;e++)if(eu[e]){if(m!=e)S.eq[m]=S.eq[e];m++;} S.ne=m; for(int e=0;e<S.ne;e++){f[nf]=&S.eq[e];isq[nf++]=true;}
  // 変数を lb = 0 に
  for(int i=0;i<S.nv;i++)if(S.lb[i]&&use[i]){int l=S.lb[i]; for(int k=0;k<nf;k++)f[k]->c+=f[k]->v[i]*l; for(int k=0;k<nd;k++){if(i==S.djv[k])S.djoj[k]+=l; if(i==S.djv[k]+1)S.djob[k]+=l;} if(S.ub[i]<INF)S.ub[i]-=l; S.lb[i]=0;
      S.val[i]-=l;
  }
  // 束ねる
  int id[NV],nn=0; int rep[NV]; for(int i=0;i<S.nv;i++){ id[i]=-1; if(!use[i])continue; bool prot=pt[i]; if(S.ub[i]==0&&!prot)continue; int j=-1;
    if(!prot)for(int a=0;a<nn&&j<0;a++){int r=rep[a]; if(pt[r])continue; bool eq=true; for(int k=0;k<nf;k++)if(f[k]->v[i]!=f[k]->v[r]){eq=false;break;} if(eq)j=a;}
    if(j>=0){int r=rep[j]; S.ub[r]=(S.ub[r]>=INF||S.ub[i]>=INF)?INF:S.ub[r]+S.ub[i];
      S.val[r]+=S.val[i];
      continue;} rep[nn]=i; id[i]=nn++; }
  // 並べ替え: 請求（L, B, 定数, 係数の和）、次に変数を列の辞書順、最後に方程式
  auto keyq=[&](const R&a){long s=0;for(int i=0;i<nn;i++)s+=a.V.v[rep[i]]*(long)(1+(S.ub[rep[i]]<INF)); return make_pair(make_pair(a.L*2+a.B,a.V.c),s);};
  for(int a=1;a<S.nq;a++)for(int b=a;b>0&&keyq(S.q[b])<keyq(S.q[b-1]);b--)swap(S.q[b],S.q[b-1]);
  sort(rep,rep+nn,[&](int a,int b){if(pt[a]||pt[b])return pt[a]&&pt[b]?a<b:(bool)pt[a]; for(int k=0;k<nf;k++)if(f[k]->v[a]!=f[k]->v[b])return f[k]->v[a]<f[k]->v[b]; return S.ub[a]<S.ub[b];});
  int ub[NV];
  long val[NV]; for(int a=0;a<nn;a++)val[a]=S.val[rep[a]]; for(int a=0;a<nn;a++)S.val[a]=val[a];
  for(int k=0;k<nf;k++){E g=K0(f[k]->c); for(int a=0;a<nn;a++)g.v[a]=f[k]->v[rep[a]]; *f[k]=g;} for(int a=0;a<nn;a++)ub[a]=S.ub[rep[a]]; for(int a=0;a<nn;a++){S.ub[a]=ub[a];S.lb[a]=0;} S.nv=nn;
  for(int k=0;k<nd;k++)for(int a=0;a<nn;a++)if(rep[a]==S.djv[k]){S.djv[k]=a;break;}
  // 方程式: 符号・公約数・重複
  m=0; for(int e=0;e<S.ne;e++){E g=S.eq[e]; int d=abs(g.c),sg=0; bool any=false; for(int i=0;i<nn;i++){d=__gcd(d,abs((int)g.v[i])); if(g.v[i]){any=true;if(!sg)sg=g.v[i]>0?1:-1;}} if(!any){if(g.c)return false;continue;} for(int i=0;i<nn;i++)g.v[i]=g.v[i]/d*sg; g.c=g.c/d*sg; bool dup=false; for(int a=0;a<m;a++)if(!memcmp(&S.eq[a],&g,sizeof g))dup=true; if(!dup)S.eq[m++]=g;} S.ne=m;
  for(int a=1;a<S.ne;a++)for(int b=a;b>0&&memcmp(&S.eq[b],&S.eq[b-1],sizeof(E))<0;b--)swap(S.eq[b],S.eq[b-1]);
  return true; }

// 記憶: 鍵 112 ビット → 残りの費用の下限 lb・上限 ub。鍵には Q に接する高さの (c, p, mm) を今の下限との差で入れ、ほかの高さの費用は入れない
struct Ent{uint64_t a,b:48,lb:8,ub:8;}; // 16 バイト、鍵は 112 ビット
 static Ent*TB; static uint64_t TM; static long long memfull=0;
static void meminit(double gb){ TM=1; while(TM*2*sizeof(Ent)<=gb*(1ull<<30))TM*=2; TB=(Ent*)calloc(TM,sizeof(Ent)); if(!TB){fprintf(stderr,"記憶が取れない\n");exit(2);} }
static void memclear(){ if(stored)memset(TB,0,TM*sizeof(Ent)); stored=0; }
static uint64_t ha,hb; static inline void mix(int64_t v){ uint64_t x=(uint64_t)v; ha=(ha^x)*0x9E3779B97F4A7C15ull; ha^=ha>>29; hb=(hb+x+0x632BE59BD9B4E019ull)*0xD6E8FEB86659FD93ull; hb^=hb>>32; }
static int KF=getenv("KF")?atoi(getenv("KF")):0; // 1: 鍵から数を省かない（省き方の検査用）。2・3: わざと誤らせた省き方（検査が誤りを見つけるかの確認用。2 は d_{h−1} が未読でも省く、3 は c をいつも省く）
static void keyof(const St&S,uint64_t&A,uint64_t&B){ ha=0x243F6A8885A308D3ull;hb=0x13198A2E03707344ull;
  mix((S.u+16)|(S.nd<0)<<8|(S.maxh+16)<<12|S.top<<20);mix(needT&~S.found); int bm=0; for(int h=LO;h<Y;h++){int i=h+OF; if(h<=S.maxh&&S.bu[i])bm|=1<<i;} mix(bm);
  for(int h=LO;h<Y;h++){int i=h+OF; if(Q[i-1]){ if(KF!=1&&h>LO&&h>S.maxh&&(KF==2||(S.found>>(h-1+OF)&1))){ bool op=false; for(int k=0;k<S.nq;k++)op|=S.q[k].B&&S.q[k].L==h-1; if(!op)continue; } /* もう h からの下りも h より上も無く、d_{h−1} は読んであり、その窓も閉じている: c′(h) の下限は動かない（d_{h−1} が未読だと、読んだときに面積の項が効き始める） */ int l=LB(S,h); if(KF!=3)mix(S.c[i]-l);mix(S.pr[i]+3*(S.U[i]-S.Up[i])+wex(S,h)-l); if(KF==1||h==LO||h<S.maxh)mix(S.mm[i]-l); /* h より上へ行けないなら p は動かず、m は要らない */ bool df=S.found>>i&1; mix(df?1:S.bu[i]?2:0); if(h==LO){mix(S.djn);if(!S.nolem&&S.djn<=3)for(int k=0;k<S.djn;k++){mix(S.djv[k]);mix(S.djoj[k]);mix(S.djob[k]);} mix(S.mm[i]-3*S.U[i]-S.pr[i]+3*S.Up[i]);} } }
  for(int q=LO;q<Y-2;q++)if(Q[q+OF]&&!(S.found>>(q+OF)&1))mix(S.wa[q+OF]);
  auto fm=[&](const E&e){mix(e.c);for(int i=0;i<S.nv;i+=4){int64_t x=0;memcpy(&x,e.v+i,min(8,2*(S.nv-i)));mix(x);}};
  mix(S.nv);for(int i=0;i<S.nv;i++)mix(S.ub[i]); for(int h=LO+2;h<=Y+1;h++){int i=h+OF; mix(S.pv[i]); if(S.pv[i]){fm(S.P[i]);mix(S.iok[i]);mix(S.ni[i]);for(int k=0;k<S.ni[i];k++)fm(S.in[i][k]);}}
  mix(S.nq);for(int k=0;k<S.nq;k++){mix(S.q[k].L*2+S.q[k].B);fm(S.q[k].V);} mix(S.ne);for(int e=0;e<S.ne;e++)fm(S.eq[e]);
  A=ha^(hb<<1|hb>>63);B=(hb&((1ull<<48)-1))|1; }
// 置き場は鍵の家から 16 個。空きがあれば入れ、無ければその 16 個のうち lb の最も小さい項目を追い出して入れる（memfull はその回数）。
// 追い出しは情報を失うだけで、残る項目の lb・ub はどれもその鍵について正しい。探索の途中で項目が追い出されうるので、書き戻しの前には look し直す（hier.h）
static Ent*look(uint64_t A,uint64_t B){ uint64_t p=(A*0xff51afd7ed558ccdull>>20)&(TM-1); Ent*v=0;
  for(int k=0;k<16;k++,p=(p+1)&(TM-1)){ Ent&e=TB[p]; if(!e.b){ e.a=A;e.b=B;e.lb=0;e.ub=255;stored++;return &e;} if(e.a==A&&e.b==B)return &e; if(!v||e.lb<v->lb)v=&e; }
  memfull++; v->a=A;v->b=B;v->lb=0;v->ub=255; return v; }
