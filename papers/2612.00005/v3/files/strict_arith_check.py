"""定理2（等号の分類）で使う算術の確認。
補題4.1 の3つの場合（ε=0、ε=1 かつ G>=1、ε=2 かつ G>=1）について、系3.2 の下界に β_xy = 1+μ_{h+ε}(m_H) を入れた値が
1+μ_ℓ(m) とちょうど等しくなる組（m >= ℓ の範囲）を全部挙げる。
証明の主張: 等しくなるのは ε=2, h=2, s=1, m_H=4, すき間 (1,0) か (0,1) の配置だけ。
使い方: python3 strict_arith_check.py [H=7] [MH=12] [SMAX=4] [GMAX=6]"""
import sys, itertools
a=[int(v) for v in sys.argv[1:]]; HMAX,MH,SMAX,GMAX=(a+[7,12,4,6][len(a):])[:4]
T=lambda g:g*(g+1)//2
def mu(l,m):
    q,r=divmod(m,l); return (l-r)*T(q)+r*T(q+1)
tight=[]; n=0; worst=None
for h in range(2,HMAX+1):
    for mH in range(MH+1):
        for s in range(1,SMAX+1):
            for gaps in itertools.product(range(GMAX+1),repeat=s+1):
                G=sum(T(g) for g in gaps); Gam=sum(gaps); l=h+s
                for eps in (0,1,2):
                    if eps>=1 and G==0: continue
                    m=mH+eps+Gam
                    if m<l: continue
                    A=mu(h+eps,mH)
                    lb=(1+A)*(1+G)+(1+gaps[0] if eps>=1 else 0)+(1+gaps[-1] if eps==2 else 0)
                    d=lb-(1+mu(l,m)); n+=1
                    assert d>=0,(h,mH,s,gaps,eps)
                    if d==0: tight.append((eps,h,s,mH,gaps))
print("調べた組:",n)
print("下界どうしが等しい組:",tight)
