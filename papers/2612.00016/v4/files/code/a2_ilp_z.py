"""A2（d < τ₀ < s′ < d′）を W₂ の窓の等号の要求で ladder_ilp に。基準 T = s′（高さ L₁ = x−1）、区切り B = d（I1 の 4 単位は d 以前の L₁..L₅）。
芯（a2_anneal.core）の高さから S₂ = 1 + Σ_{[s′, r₀)} (u − (x−2))、S₃ = 1 + Σ_{[s′, r₁)} (u − (x−3)) を出す。
W′ の単位（≥ 3）は ILP の外。要るのは ILP + 3 ≥ 13（両方払い）。python3 a2_ilp.py"""
from ladder_ilp import solve
from a2_anneal import core, WVS, PATHS

def S23(wv, path):
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    sp = 9                                   # s′ の位置（c0 から 9 歩、高さ x−1）
    assert hs[sp] == -1
    k = max(i for i in range(len(C) - 5) if C[i:i + 6] == ['-', '-', '+', '+', '+', '+'] and hs[i] == 0)
    r1, r0 = k + 2, k + 3
    S2 = 1 + sum(hs[i] + 2 for i in range(sp, r0)); S3 = 1 + sum(hs[i] + 3 for i in range(sp, r1))
    return S2, S3

brk = dict(capb=-1, capa=-1, reach=(0,), d2T=True, b1=4, b1h=(1, 2, 3, 4, 5), desc=lambda j: 0, pos=None, d2after=True,
           after_min={0: 2, -1: 1, 'Nh': 1}, top1=True)   # [d, s′) に d と h₀（x から）、x+1 からと x+2 からの下り
kw = dict(H=7, Hmin=-1, count=list(range(-1, 6)), fresh=True, brk=brk, zero=(-1,))   # x+1 の D₂ は s′ より後の d′
for wv in WVS:
    for path in PATHS:
        S2, S3 = S23(wv, path)
        v = solve([(2, S2), (3, S3)], **kw)[0]
        print('W′', ''.join(wv), '道', ''.join(path), '要求', (2, S2), (3, S3), 'ILP', v, '+3 =', (v + 3) if v is not None else None, '要る 13', flush=True)
