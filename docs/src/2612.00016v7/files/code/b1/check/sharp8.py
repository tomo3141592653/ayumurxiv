"""値 8 がちょうど出る語 (Q = {−5}、順序 M) を、定義だけから数え直す（common.py・fast_inspect.py・back1.cpp を使わない）。
定義: 上り r（高さ q → q+1）は、s < r、u_s = q−1、Σ_{[s,r)} (u_i − (q−1)) = −1 となる s があるとき証人つき。払いは A = r の直前の q+1 からの下り。それが無ければ
B = 一番早い証人 σ から r までの、q−1 からの最初の下り。c(h) = 4D_0 + D_1、T_1/T_2 = 払いが2つついた下りの次が上り/下りの高さ。語の後ろは上りだけを足す。"""
import sys
W="++-------++++++++-+----+-++++-+-+-+--+-++++---+++-+-++++-------++-+-+-+-+++-+-++-+++++-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+--+++-+-+--+-+-+-+-+-+-+-+-+-+-+-+-++--+-++"
def score(w,tail=60):
    w=w+'+'*tail; u=[0]
    for c in w: u.append(u[-1]+(1 if c=='+' else -1))
    A=set(); B=set()
    for r,c in enumerate(w):
        if c=='-': continue
        q=u[r]; wit=[s for s in range(r) if u[s]==q-1 and sum(u[i]-(q-1) for i in range(s,r))==-1]
        if not wit: continue
        d=[t for t in range(r) if w[t]=='-' and u[t]==q+1]
        if d: assert d[-1] not in A; A.add(d[-1])
        else:
            t=next(t for t in range(wit[0],r) if w[t]=='-' and u[t]==q-1); assert t not in B; B.add(t)
    c={}; T1=set(); T2=set()
    for t,ch in enumerate(w):
        if ch=='+': continue
        k=(t in A)+(t in B); c[u[t]]=c.get(u[t],0)+(4,1,0)[k]
        if k==2: (T1 if w[t+1]=='+' else T2).add(u[t])
    res=[]
    for x in sorted(T1):
        if x+1 in T1 and x-1 not in T1:
            cc=[c.get(h,0)-2*(h-1 in T2) for h in range(x-5,x+1)]
            res.append((sum(cc),x,cc,[q-x for q in sorted(T2) if x-6<=q<x]))
    return res,sorted(T1),sorted(T2),u
if __name__=='__main__':
    for w in sys.argv[1:] or [W]:
        for tail in (30,60,200):
            r,T1,T2,u=score(w,tail); print('長さ',len(w),'足した上り',tail,'(和, x, c′(x−5..x), Q)',r,'T1',T1,'T2',T2)
