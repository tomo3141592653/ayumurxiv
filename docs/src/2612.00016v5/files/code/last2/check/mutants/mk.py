"""点検用: わざと誤らせた版を作る（なぞる検査が新しい所を踏んでいるかを見る）"""
src=open('hs.cpp').read()
def mk(name,old,new):
    assert src.count(old)==1,(name,src.count(old)); open(name+'.cpp','w').write(src.replace(old,new))
# M1: y−1 の高さで n_d を誤って 1 にする
mk('m1','int nd=(!df&&(S.bu[i]||(!Q[i]&&!t1ok(h)&&h<Y-1)))?1:0;','int nd=(!df&&(S.bu[i]||(!Q[i]&&!t1ok(h)&&h<Y-1)))?1:0; if(h==Y-1)nd=1;')
# M2: y−2 の B の請求の値を 1 ずらす
mk('m2','r.L=h-2;r.B=B;r.V=S.P[h+OF]; }','r.L=h-2;r.B=B;r.V=S.P[h+OF]; if(B&&h==Y)r.V.c+=1; }')
# M3: y−1 からの下りを全部「窓の外」に数える（PLAIN0 でも p = m）
mk('m3','if(v==PLAIN0){ if(haveV&&!addeq(W,V0))GF("窓 y−1"); check(W,0); return; }','if(v==PLAIN0){ if(haveV&&!addeq(W,V0))GF("窓 y−1"); W.pr[i]=W.mm[i];W.Up[i]=W.U[i]; check(W,0); return; }')
# M4: 補題 AR の面積を q = y−2 にも数える（数えても正しいはずなので、切られないのが期待）
mk('m4','for(int q=LO;q<Y-2;q++){int i=q+OF; if(!Q[i]||q<=u)continue; if(S.found>>i&1){bool op=false;','for(int q=LO;q<Y-1;q++){int i=q+OF; if(!Q[i]||q<=u)continue; if(S.found>>i&1){bool op=false;')
# M5: 深い束の面積の寄与を1段深く数える（LO の読み替えを誤った形）
mk('m5','warea(T,LO-1,2*J0+1,J0);}','warea(T,LO-2,2*J0+1,J0);}')
