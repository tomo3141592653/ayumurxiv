# ws.cpp に「なぞった語がどの枝を通ったか」の数え上げを足した写し check/ws_cov.cpp を作る（ws.cpp 自体は書き換えない）
s=open('ws.cpp').read(); g=open('guide.h').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old,s.count(old))
    s=s.replace(old,new)
s=s.replace('static int trueC[16];','static int trueC[16]; static long cov[80]; static const char*covn[80];\n#define COV(i,nm,cond) do{ covn[i]=nm; if(cond) cov[i]++; }while(0)')
rep('State s; base(s); s.gd=gd; s.gt=tstart; Ctx c{k,0,false}; path.clear();','State s; base(s); s.gd=gd; s.gt=tstart; Ctx c{k,0,false}; path.clear(); if(gd){ COV(0,"順1 sm=0 (y+1 は左の塊)",o==1&&sm==0); COV(1,"順1 sm=1 (最後の塊に f)",o==1&&sm==1); COV(2,"順1 yf",o==1&&sm==2); COV(3,"順1 yg",o==1&&sm==3); COV(4,"順2",o==2); COV(5,"順1 yg で y-2 が Q",o==1&&sm==3&&qh(Y-1)); COV(6,"順2 で y-2 が Q",o==2&&qh(Y-1)); COV(7,"Qlow の位置",Qlow); }')
rep('if(ok) finish(t,Lin(1),Lin(),Lin(),false,delta,0,Lin(),nullptr,nm+"(0)",ch); }','if(gd){ COV(10,"塊(0) 順2の始まり",start==2); COV(11,"塊(0) B で条件つき (k=0,a=0)",condB&&ok); COV(12,"塊(0) wait3 中",s0.wait3); COV(13,"塊(0) y-1 の下りが d で P_{y+1} 不明",B&&!condB); } if(ok) finish(t,Lin(1),Lin(),Lin(),false,delta,0,Lin(),nullptr,nm+"(0)",ch); }')
rep('finish(t,n1,n2,n3,true,delta,0,Lin(),nullptr,nm+"(y)",ch); }\n      if(c.found) return;\n      if(!gd||infix)','if(gd){ COV(14,"wait3 の塊(最初でない)",true); COV(15,"wait3 の塊(最初でない) y+1 を訪れる",cn3>0); COV(16,"wait3 の塊(最初でない) y+1 を 2 回以上",cn3>1); } finish(t,n1,n2,n3,true,delta,0,Lin(),nullptr,nm+"(y)",ch); }\n      if(c.found) return;\n      if(!gd||infix)')
rep('Lin pf(mutate_==8?2:1); pf.add(q,1,gq);','if(gd){ COV(17,"wait3 の塊(最初の訪問を含む)",true); COV(18,"同 q>0",gq>0); COV(19,"同 y+1 を 2 回以上",cn3>1); COV(20,"同 f の後に y の下りが 2 回以上",va>0); COV(21,"同 右端の下りが a",ch==\'a\'); COV(22,"同 右端の下りが u",ch==\'n\'); } Lin pf(mutate_==8?2:1); pf.add(q,1,gq);')
rep('{ State t; cp(&t,s); int v=newVar(t); if(addEq(t,V0)){','{ State t; cp(&t,s); int v=newVar(t); if(gd&&V0.a[TR]==0){ COV(23,"B(y-1) k=0 で y を訪れる塊",true); } if(addEq(t,V0)){')
rep('if(!gd||(gk>=1&&gk<=a)){ Row e=V0;','if(gd&&gk>=1&&gk<=a){ COV(24,"B(y-1) k>=1",true); COV(25,"B(y-1) k>=2",gk>=2); COV(26,"B(y-1) k<a",gk<a); } if(!gd||(gk>=1&&gk<=a)){ Row e=V0;')
rep('State t; cp(&t,s); int m=newVar(t),nn=newVar(t); Lin n1(3),n2(2);','if(gd){ COV(28,"d_y を含む塊",true); COV(29,"同 順2 の始まりの塊",start==2); COV(30,"同 左に 1 組より多い (n>0)",gn>0); COV(31,"同 右に m>1",gm>1); COV(32,"同 右端の下りが a/u",start==0&&ch!=\'d\'); } State t; cp(&t,s); int m=newVar(t),nn=newVar(t); Lin n1(3),n2(2);')
rep('if(!gd||dy<0){ State t; cp(&t,s); int v=newVar(t);','if(gd&&dy<0){ COV(33,"ふつうの y を訪れる塊",true); COV(34,"同 d_y 未読のまま (順2)",needY); COV(35,"同 B(y-1) で P 不明",B); } if(!gd||dy<0){ State t; cp(&t,s); int v=newVar(t);')
rep('downTo(s,0,kind>0,0,c,kind==0?". ":kind==1?"[1] ":"[~] ",want);','if(s0.gd){ COV(36,"深い塊 j=0",kind==0); COV(37,"深い塊 j=1",kind==1); COV(38,"深い塊 j>=2",kind==2); COV(39,"深い塊 j>=1 で Qlow",kind>0&&Qlow); COV(40,"LO の下りが d (Type II, 深い塊の前)",want==\'d\'&&kind>0); COV(41,"LO の下りが d (Type I)",want==\'d\'&&kind==0); COV(42,"LO の下りが b",want==\'b\'); COV(43,"深い塊で W が動く",({bool z=false; for(int q=0;q<=Y-3;q++) if(((Qm>>q)&1)&&((s.need>>q)&1)) z=true; z;})); COV(44,"深い塊 Qlow で 2 個目以上 (g>=2)",Qlow&&s.g>=2); COV(45,"深い塊 Qlow で e0>=3",Qlow&&s.e[0]>=3); } downTo(s,0,kind>0,0,c,kind==0?". ":kind==1?"[1] ":"[~] ",want);')
rep('bool A=ch==\'a\'||ch==\'d\',B=ch==\'b\'||ch==\'d\';\n    bool condA','bool A=ch==\'a\'||ch==\'d\',B=ch==\'b\'||ch==\'d\'; if(s0.gd){ COV(46,"下り d Type II",ch==\'d\'&&typeII); COV(47,"下り d Type II 高さ y-2",ch==\'d\'&&typeII&&v==Y-2); COV(48,"下り d Type I (REQ 以外)",ch==\'d\'&&!typeII&&!((REQm>>v)&1)); COV(49,"下り b",ch==\'b\'); COV(50,"下り b 高さ y-2",ch==\'b\'&&v==Y-2); COV(51,"下り b/d で P_{v+2} あり",B&&((s0.Pk>>(v+2))&1)); COV(52,"下り b/d で P_{v+2} なし",B&&!((s0.Pk>>(v+2))&1)); COV(53,"Lemma AR の項 >0",ch==\'d\'&&((Qm>>v)&1)&&v<=Y-3&&s.W[v]+0>4); COV(54,"下り d Type II 高さ y-2 順2",ch==\'d\'&&typeII&&v==Y-2&&!((s0.used>>(Y-1))&1)==false); COV(55,"下り d Type II 高さ LO (x+LO が Q)",ch==\'d\'&&typeII&&v==0); }\n    bool condA')
rep('for(int i=0;i<nca&&!c.found;i++){ State t; cp(&t,s); if(addEq(t,cs[i])) arrive(t,delta,c,0,&l2); }','for(int i=0;i<nca&&!c.found;i++){ State t; cp(&t,s); if(addEq(t,cs[i])){ if(t.gd) COV(56,"A の証人が内側の候補（式で）",true); arrive(t,delta,c,0,&l2);} }')
rep('addReq(s,v-2,false,PA); arrive(s,delta,c,0,&l2);','if(s.gd) COV(57,"A の請求を開く",true); addReq(s,v-2,false,PA); arrive(s,delta,c,0,&l2);')
rep('if(addEq(s2,r)) arrive(s2,delta,c,i,lab);','if(addEq(s2,r)){ if(s2.gd){ COV(58,"請求を式で閉じる A",!s.rB[i]); COV(59,"請求を式で閉じる B",s.rB[i]); } arrive(s2,delta,c,i,lab); }')
rep('if(isConst(r)){ if(r.a[0]==0){ int l=--s.nreq;','if(isConst(r)){ if(r.a[0]==0){ if(s.gd){ COV(60,"請求を定数 0 で閉じる A",!s.rB[i]); COV(61,"請求を定数 0 で閉じる B",s.rB[i]); } int l=--s.nreq;')
rep('int b=max((int)s.A1[h],x); if(b>0){','int b=max((int)s.A1[h],x); if(s.gd&&b>0){ COV(62,"Lemma W の項で費用",h==0&&x>s.A2[h]&&x>=s.A1[h]); COV(63,"p+3m0 の側で費用",x>s.A1[h]); COV(64,"c-2 の側で費用",s.A1[h]>x); } if(b>0){')
rep('for(int h=0;h<Y;h++) if((h<pend||(mutate_==9&&h==pend))&&s.e[h]){','for(int h=0;h<Y;h++) if((h<pend||(mutate_==9&&h==pend))&&s.e[h]){ if(s.gd){ COV(65,"pending で e→p",true); COV(66,"pending で e→p (wait3 から)",s.wait3); COV(67,"pending で e→p (高さ LO, Qlow)",h==0&&Qlow); }')
rep('int nb=s.nblk, sg=n-nb; ','int nb=s.nblk, sg=n-nb; if(s.gd){ COV(68,"Test W が働く (r<=4)",true); COV(69,"Test W 塊あり",nb>0); COV(70,"Test W 塊 2 個以上",nb>1); COV(71,"Test W r<=1",r<=1);} ')
rep('if(term){ if(s.mn&&!testW(s,b)){ twCut++; return false; }','if(term&&s.gd){ COV(72,"終わりの状態",true); COV(73,"終わりの状態 u=LO で e0>0, Qlow",Qlow&&s.u==0&&s.e[0]>0); COV(74,"終わりの状態 語の頭より後 (gt>0)",s.gt>0); } if(term){ if(s.mn&&!testW(s,b)){ twCut++; return false; }')
rep('if(B){ if((s.Pk>>(v+2))&1){ Row pb=s.P[v+2];','if(B){ if(s.gd) COV(75,"B の請求 高さ y-2 (P_y)",v==Y-2&&((s.Pk>>(v+2))&1)); if((s.Pk>>(v+2))&1){ Row pb=s.P[v+2];')
open('check/ws_cov.cpp','w').write(s)
old='printf("なぞり: 語'
assert old in g
g=g.replace(old,'for(int i=0;i<80;i++) if(covn[i]) printf("  [%2d] %-50s %ld\\n",i,covn[i],cov[i]);\n  printf("なぞり: 語')
open('check/guide.h','w').write(g)


# ---- 珍しい枝に当たった語を優先して変える
old="if(np>n0&&(qs.size()>before||rand()%20==0)){ if(live.size()<20000) live.push_back(w); else live[ix]=w; } } }"
assert old in g
new="""bool rare=false; for(int i=0;i<80;i++) if(cov[i]>cov0[i]&&cov0[i]<RARE){ rare=true; if(cov0[i]==0&&getenv("SHOW")) printf("初めて [%d] %s: %s\\n",i,covn[i],w.c_str()); } memcpy(cov0,cov,sizeof cov);
      if(rare) for(int z=0;z<8;z++) fav.push_back(w);
      if(np>n0&&(qs.size()>before||rare||rand()%20==0)){ if(live.size()<20000) live.push_back(w); else live[ix]=w; } } }"""
g=g.replace(old,new)
old2="while(time(0)-t<secs&&live.size()){ size_t ix=rand()%live.size(); string w=live[ix];"
assert old2 in g
g=g.replace(old2,"""static long cov0[80]; const long RARE=getenv("RARE")?atol(getenv("RARE")):30; vector<string> fav; for(auto&w:pool) if(w.size()<=160) guideWord(w); memcpy(cov0,cov,sizeof cov);
    while(time(0)-t<secs&&live.size()){ size_t ix=rand()%live.size(); string w=live[ix]; if(fav.size()&&rand()%2){ w=fav[rand()%fav.size()]; }""")
open('check/guide.h','w').write(g)

# ---- 表の検査: 探索で埋まった表の下限を、本物の語の道の上の状態に当てる（下限が本当の残りを超えたら誤り）
s=open('check/ws_cov.cpp').read()
def rep2(old,new):
    global s
    assert s.count(old)==1,(old,s.count(old)); s=s.replace(old,new)
rep2('time_t t0; double limitSec=0; ','time_t t0; double limitSec=0; static bool relax(const State&s,int kind,int i,State&t,Key&k,int&delta);\nbool tabCheck=false; unsigned tQm; bool tQlow; int tOrder; long tabN=0,tabHit=0,tabViol=0,tabRel=0,tabRelHit=0,tabRelViol=0,tabRelDead=0,tabSmall=0;\n')
rep2('  bool memo=!s.gd;\n  bool forced=s.u==Y-1;','''  bool memo=!s.gd;
  bool forced=s.u==Y-1;
  if(s.gd&&tabCheck&&!forced){ tabN++; if(b<=14) tabSmall++;
    if(Ent*e=find(k)){ tabHit++; if((int)(e->b&255)>=b){ tabViol++; if(tabViol<4) printf("表の誤り: 道の上の状態の下限 %d >= 残り %d (t=%d u=%d)\\n",(int)(e->b&255),b,s.gt,s.u+LO); } }
    for(int kind=0;kind<3;kind++){ int m=kind==2?s.nreq:1; for(int i=0;i<m;i++){ State t; Key kt; int d=0; bool alive=relax(s,kind,i,t,kt,d); tabRel++;
      if(!alive||d){ tabRelDead++; if(tabRelDead<4) printf("表の誤り: 忘れた状態が死んだ/費用が増えた kind=%d\\n",kind); continue; }
      if(Ent*e=find(kt)){ tabRelHit++; if((int)(e->b&255)>=b){ tabRelViol++; if(tabRelViol<4) printf("表の誤り: 忘れた状態の下限 %d >= 残り %d kind=%d (t=%d u=%d)\\n",(int)(e->b&255),b,kind,s.gt,s.u+LO); } } } } }''')
rep2('  if(rawMode) printf("鍵の検査','''  for(int i=7;i<argc;i++) if(!strncmp(argv[i],"tab=",4)){ tabCheck=true; tQm=Qm; tQlow=Qlow; tOrder=order_; setenv("RELMAX","-1",1); int sc=20; unsigned sd=1; for(int j=7;j<argc;j++){ if(!strncmp(argv[j],"secs=",5)) sc=atoi(argv[j]+5); if(!strncmp(argv[j],"seed=",5)) sd=atoi(argv[j]+5); }
    nodes=0; if(getenv("MUT0")) mutate_=0; runGuide(argv[i]+4,sc,sd); printf("表の検査: 道の上の状態 %ld（残り 14 以下 %ld）、表にあった %ld、誤り %ld / 忘れた状態 %ld、表にあった %ld、誤り %ld、死んだ %ld\\n",tabN,tabSmall,tabHit,tabViol,tabRel,tabRelHit,tabRelViol,tabRelDead); }
  if(rawMode) printf("鍵の検査''')
open('check/ws_cov.cpp','w').write(s)
g=open('check/guide.h').read()
old="int o=d1<dy?1:2; K=sum+1;"
assert old in g
g=g.replace(old,"int o=d1<dy?1:2; if(tabCheck&&(Qm!=tQm||Qlow!=tQlow||o!=tOrder)){ Qm=tQm; Qlow=tQlow; continue; } K=sum+1;")
g=g.replace("static Word analyse","extern bool tabCheck; extern unsigned tQm; extern bool tQlow; extern int tOrder;\nstatic Word analyse")
open('check/guide.h','w').write(g)
