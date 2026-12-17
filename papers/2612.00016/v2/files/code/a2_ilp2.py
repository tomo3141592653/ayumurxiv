"""A2 の ILP（a2_ilp_z の設定）に、W′ の下りの払いを場合分けで入れる。
W′ の下り e（高さ y）ごとに: 中に証人があれば要求なし、無ければ A（前の部分に要求 (j, S)、j = 2 − (y − x)、
S = 1 + Σ_{[s′, r)} (u − (x − j))、r は e の戻り）か 払わない（+3）。
合計 = ILP + W′ の下りの本数 + 3·(払わない本数) + (T₁, s₂) の x+1 の下り（道ごと）。要るのは 13（両方払い）。"""
import itertools
from ladder_ilp import solve
from a2_anneal import core, WVS, PATHS

brk = dict(capb=-1, capa=-1, reach=(0,), d2T=True, b1=4, b1h=(1, 2, 3, 4, 5), desc=lambda j: 0, pos=None, d2after=True,
           after_min={0: 2, -1: 1, 'Nh': 1}, top1=True)
kw = dict(H=7, Hmin=-1, count=list(range(-1, 6)), fresh=True, brk=brk, zero=(-1,))
SP = 9
PATH_UNITS = {'-+-': 0, '-+-+-': 1, '-+++---': 0}   # T₁ 後の降り（x+1 の下り 1 本）は目標 13 = 16 − 3 の 3 にもう入っている。道で余分なのは 2 本目から

def analyse_core(wv, path):
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    k = max(i for i in range(len(C) - 5) if C[i:i + 6] == ['-', '-', '+', '+', '+', '+'] and hs[i] == 0)
    r1, r0 = k + 2, k + 3
    S2 = 1 + sum(hs[i] + 2 for i in range(SP, r0)); S3 = 1 + sum(hs[i] + 3 for i in range(SP, r1))
    end = SP + len(wv)                     # W′ の終わり（x−1 に戻った時刻）
    wdowns = []
    for i in range(SP, end):
        if C[i] != '-': continue
        y = hs[i]; r = next(t for t in range(i + 1, len(hs)) if hs[t] == y)   # 戻った時刻（その一つ前が戻りの上り）
        rr = r - 1
        j = 2 - y; wh = y - 2
        inner = any(hs[s] == wh and sum(hs[t] - wh for t in range(s, rr)) == -1 for s in range(SP, rr))
        S = 1 + sum(hs[t] + j for t in range(SP, rr))
        wdowns.append((y, j, S, inner))
    return (2, S2), (3, S3), wdowns

if __name__ == '__main__':
    worst = None
    for wv in WVS:
        for path in PATHS:
            q2, q3, wd = analyse_core(wv, path)
            best = None
            for ch in itertools.product('AU', repeat=len(wd)):
                reqs = [q2, q3]; extra = len(wd)
                for (y, j, S, inner), c in zip(wd, ch):
                    if c == 'U': extra += 3
                    elif not inner: reqs.append((j, S))
                if extra + PATH_UNITS[''.join(path)] >= 13: v = 0
                else:
                    v = solve(reqs, **kw)[0]; v = 99 if v is None else v
                tot = v + extra + PATH_UNITS[''.join(path)]
                if best is None or tot < best[0]: best = (tot, ch, reqs)
            print('W′', ''.join(wv), '道', ''.join(path), 'W′ の下り', wd, '最小', best, flush=True)
            if worst is None or best[0] < worst[0]: worst = best
    print('全体の最小', worst[0], '要る 13')
