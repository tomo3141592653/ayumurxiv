"""(B₁) B(b)/(c) の尾の値 P = Σ_{[f_x, d′]} (u − L₁) の集合を有限の場合分けで確かめる。
本文の帰結: τ = d+3（τ の窓）、[f_x, d) は x と x+1 の往復 k 回、d+1 = x−1, d+2 = x, d+3 = x+1, d+4 = x+2。
P = 3k + 1 + Q、Q = Σ_{[d+2, d′]} (r + 1)（r = u − x）。
[d+4, d′] の道は r ∈ {0,1,2}（x+3 は τ₃ > d′ まで来ない、x の下りは d だけ）、d′ は r = 1 からの下り。
τ₃ の窓: σ（r = 1）で Σ_{[σ, τ₃)} (r − 1) = −1。d′ より後の [d′+2, τ₃) の和 R は自由に選べる（谷で −1、x+2 で +1）。
B が d′ に来る ⇔ 最早の証人 σ_min が (d′ より前の最後の x+1 の下り, d′] にある。
最早性: σ より前の x+1 の時刻 σ′ で Σ_{[σ′, σ)} (r − 1) = 0 となるものが無い（同じ R で証人になるから）。
d より前の σ′（後ろから j 番目、1 ≤ j ≤ k）は Σ = Z − j − 3（Z = Σ_{[d+4, σ)} (r − 1)）、σ′ = d+3 は Z。
Q ≤ QMAX の道を全部並べて、k ごとに実現できる Q を出す。"""
import sys
QMAX=int(sys.argv[1]) if len(sys.argv)>1 else 16
KMAX=int(sys.argv[2]) if len(sys.argv)>2 else 12
feas={k:set() for k in range(KMAX+1)}
def check(path):
    # path: [d+4, d′] の r の列。path[0] = 2, path[-1] = 1（d′）、d′ の次は 0
    Q=1+2+sum(r+1 for r in path)
    # 道の中の x+1 の下り（1 → 0）の時刻
    downs=[i for i in range(len(path)-1) if path[i]==1 and path[i+1]==0]
    last=downs[-1] if downs else -1
    cands=[i for i in range(last+1, len(path)) if path[i]==1]
    for k in range(KMAX+1):
        ok=False
        for s in cands:
            Z=sum(path[q]-1 for q in range(0,s))
            bad = (Z==0)   # σ′ = d+3
            bad = bad or any(Z-j-3==0 for j in range(1,k+1))
            # σ′ が [d+4, σ) の x+1 の時刻
            bad = bad or any(path[sp]==1 and sum(path[q]-1 for q in range(sp,s))==0 for sp in range(0,s))
            if not bad: ok=True; break
        if ok: feas[k].add(Q)
def gen(path,Q):
    if Q>QMAX: return
    if path[-1]==1 and len(path)>1: check(path)
    for st in (1,-1):
        r=path[-1]+st
        if 0<=r<=2: gen(path+[r], Q+r+1)
gen([2], 1+2+3)
for k in range(KMAX+1):
    print("k",k,"Q ≤",QMAX,"で実現できる Q:",sorted(feas[k]),"→ P − 3k:",sorted(q+1 for q in feas[k]))
