"""(C) Case A を部品から組んだ語で探す。焼きなましが条件を満たす語をなかなか見つけないので、形を決めて前の部分だけ乱数にする。
語（高さは x からの差）:
  登り（0 から x−1−k まで）+ 前の部分（乱数、x−1 以下、最後に s′ で x−1）+ (MC) の塊（g と V の順 a/b、d−1 = x−1、d = x の初到達）
  + d の後 x−1, x, x+1(τ₀), x+2, x+1 = d′ + d′ から s₂ への道（順序 5 の最短: x, x+1, s₂ = x）+ W₂（x, x−1, x−2, x−1, x, x+1, x+2 = d₂）
  + d₂ の後 x+1, x+2 + 後ろ（乱数の登りと寄り道）
実際の払いの規則（anneal_b1case.c と同じ）で、x, x+1, x+2 ∈ T₁、[x−7, x+2] に Type II なし、s₂ > T₁ を満たす語の Σ_{x−5}^{x+1} c を出す。
python3 cA_construct.py seed trials
"""
import random, sys
from cA_inspect import analyse


def build(rng, X):
    w = []
    h = 0
    def go(t):
        nonlocal h
        while h < t: w.append('+'); h += 1
        while h > t: w.append('-'); h -= 1
    top = X - 1
    go(X - rng.randint(2, 9))
    # 前の部分: x−1 以下、x−11 以上の乱数の歩み（深い谷を混ぜる）
    for _ in range(rng.randint(5, 140)):
        r = rng.random()
        if r < 0.3:   # 深い谷
            dep = rng.randint(2, 9); lo = max(X - 16, h - dep)
            hh = h; go(lo); go(hh)
        elif r < 0.55:
            if h < top: w.append('+'); h += 1
            else: w.append('-'); h -= 1
        else:
            if h > X - 16: w.append('-'); h -= 1
            else: w.append('+'); h += 1
    go(top)
    # (MC): s′ = x−1、g = (x−1, x−2, x−1)、V = (x−1, x−2, x−3, x−4, x−3, x−2, x−1)
    g = ['-', '+']; V = ['-', '-', '-', '+', '+', '+']
    w += (g + V) if rng.random() < 0.5 else (V + g)
    # d−1 = x−1 → d = x（初到達）
    w += ['+']                      # 時刻 d で x
    w += ['-', '+', '+', '+', '-']  # d+1 x−1, d+2 x, d+3 x+1(τ₀), d+4 x+2, d+5 x+1 = d′
    o6 = rng.random() < 0.5
    if o6: path = ['-', '+', '+', '+', '-', '-', '-']   # 順序 6: d′, x, x+1, x+2 = τ₁, x+3, x+2, x+1, s₂ = x
    else: path = rng.choice([['-', '+', '-'], ['-', '+', '-', '+', '-']])   # 順序 5
    w += path                       # d′ から s₂（x）へ
    w += ['-', '-', '+', '+', '+', '+']   # W₂: x−1, x−2, x−1, x, x+1, x+2 = d₂
    w += ['-', '+']                 # d₂+1 x+1, d₂+2 x+2
    if not o6: w += ['-', '+'] * rng.randint(0, 16)   # 順序 5: d′ の B 窓のために x+2 ↔ x+1 の往復
    # 後ろ: 登りと寄り道
    h2 = X + 2
    for _ in range(rng.randint(3, 40)):
        if rng.random() < 0.65: w.append('+'); h2 += 1
        else: w.append('-'); h2 -= 1
    return ''.join(w)


def value(wd):
    u, P, cnt, kind, first, T1t, T2 = analyse(wd)
    best = None
    for x in sorted(T1t):
        if x + 1 not in T1t or x + 2 not in T1t: continue
        if any(h in T2 for h in range(x - 7, x + 3)): continue
        d1, d2 = T1t[x + 1], T1t[x + 2]
        tau0 = first.get(x + 2, 10**9) - 1; T1 = max(d1, tau0); t = d2 + 1
        s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
        if s2 is None or s2 <= T1: continue
        val = sum((4 if cnt[d] == 0 else (1 if cnt[d] == 1 else 0)) for d in range(len(wd)) if wd[d] == '-' and x - 5 <= u[d] <= x + 1)
        paid = sum(1 for d in (s2, s2 + 1) if wd[d] == '-' and cnt[d] >= 1)   # 最小の W₂ なら e₀ = s₂、e₁ = s₂+1
        if best is None or val < best[0]: best = (val, x, paid)
    return best


if __name__ == '__main__':
    seed = int(sys.argv[1]); trials = int(sys.argv[2])
    rng = random.Random(seed); ok = 0; mn = None; byp = {}; mnp = {}
    for _ in range(trials):
        X = 20
        wd = build(rng, X)
        v = value(wd)
        if v is None: continue
        ok += 1; byp[v[2]] = byp.get(v[2], 0) + 1
        if v[2] >= 1 and (mnp.get(v[2]) is None or v[0] < mnp[v[2]][0]):
            mnp[v[2]] = (v[0], wd); print('W₂ の払い', v[2], '本で新しい最小', v[0], '長さ', len(wd), wd, flush=True)
        if mn is None or v[0] < mn[0]: mn = (v[0], v[1], wd)
    print('条件を満たした語', ok, '/', trials, '最小', mn[0] if mn else None, 'W₂ の払いの本数ごとの語数', byp, '最小', {k: m[0] for k, m in mnp.items()})
