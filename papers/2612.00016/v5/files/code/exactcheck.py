"""localdual の証明書を整数で厳密に確かめる（y と分け前を D 倍して切り捨て）。
 (1) 各不等式で 分け前の和 ≤ y·v、(2) 高さ 0 の被覆 Σ y ≤ D（高さ 0 を含みうる錨の並び全部）、
 (3) 送り手 0 の需要 Σ 分け前 ≥ 2D（[−4−R, R] の並び全部）、(4) 不等式の区間が [min S−5, max S−1] に入る。
python3 exactcheck.py file.json [D] [縮める率]"""
import sys, json, math
d=json.load(open(sys.argv[1])); R=d['R']; offs=d['offs']; INEQ=d['ineq']
D=int(sys.argv[2]) if len(sys.argv)>2 else 10**6; shrink=float(sys.argv[3]) if len(sys.argv)>3 else 0.995
import os
from fractions import Fraction
TOPW=Fraction(os.environ['R3XW']) if os.environ.get('R3XW') else None   # (C_λ): r3 の最上の高さ（hi）を重み λ で数えた証明書
ALLOW_TOP=os.environ.get('ALLOW_TOP')=='1'   # 区間が max S に届く不等式を許す（命題の左辺を全部の高さの和にする版。lemmas.md 12/9）
for nm,lo,hi,v,req in INEQ:
    assert lo>=-5 and (ALLOW_TOP or hi<=max(list(req)+[0])-1), ('区間がはみ出す',nm)   # (4)
    assert float(v).is_integer()
yi={k:math.floor(v*D) for k,v in d['y'].items()}
si={}
for k,v in d['share'].items():
    p,nm,o=k.split(':'); si[(int(p),nm,int(o))]=math.floor(v*D*shrink)
# (1)
for (p,nm,o) in list(si):
    pass
tot={}
for (p,nm,o),v in si.items(): tot[(p,nm)]=tot.get((p,nm),0)+v
vv={iq[0]:int(iq[3]) for iq in INEQ}
# 切り捨てで分け前が上限 y·v を超えたら、その不等式の分け前を比例で縮める（整数の切り捨て）
for (p,nm),t in tot.items():
    cap=yi.get(f'{p}:{nm}',0)*vv[nm]
    if t>cap:
        for key in [k for k in si if k[0]==p and k[1]==nm]: si[key]=si[key]*cap//t
for (p,nm) in tot:
    t=sum(v for k,v in si.items() if k[0]==p and k[1]==nm)
    assert t<=yi.get(f'{p}:{nm}',0)*vv[nm]
def pat(Sset,x):
    p=0
    for j,o in enumerate(offs):
        if x+o in Sset: p|=1<<j
    return p
# (2) 被覆
LO=min(i[1] for i in INEQ); HI=max(i[2] for i in INEQ)
xs=list(range(-HI,-LO+1)); base=xs[0]-R; width=xs[-1]+R-base+1
worst=0
for m in range(1<<width):
    Sset={base+i for i in range(width) if m>>i&1}
    cov=0
    for x in xs:
        if x not in Sset: continue
        p=pat(Sset,x)
        for nm,lo,hi,v,req in INEQ:
            if x+lo<=0<=x+hi:
                w=TOPW if (TOPW is not None and nm=='r3' and x+hi==0) else 1
                cov+=yi.get(f'{p}:{nm}',0)*w
    worst=max(worst,cov)
assert worst<=D, ('被覆が 1 を超える',worst/D)
# (3) 需要
w2=list(range(-4-R,R+1)); mind=None
for m in range(1<<len(w2)):
    Sset={w2[i] for i in range(len(w2)) if m>>i&1}
    if 0 not in Sset: continue
    dem=0
    for a in range(-4,1):
        if a not in Sset: continue
        p=pat(Sset,a)
        for nm,lo,hi,v,req in INEQ:
            if -a==0 or -a in req:
                dem+=si.get((p,nm,-a),0)
    mind=dem if mind is None else min(mind,dem)
assert mind>=2*D, ('需要が足りない',mind/D)
print('厳密に成立: 最大の被覆',worst/D,'送り手あたりの最小',mind/D)
