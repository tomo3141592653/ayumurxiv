"""A2 の芯の W₂ の二つの窓が、前の部分 W に要る和をちょうど満たすときの、W の帯（x−5..x−1）の下りの単位の最小。
c0 = 芯の始まり（高さ x−2）。e₀ の窓: ∃ s ∈ W, u(s) = x−2, Σ_{[s, c0)} (u − (x−2)) = −1 − R2、R2 = Σ_{[c0, r₀)} (u − (x−2))。
e₁ の窓: ∃ s′ ∈ W, u(s′) = x−3, Σ_{[s′, c0)} (u − (x−3)) = −1 − R3、R3 = Σ_{[c0, r₁)} (u − (x−3))。
（芯の中に証人が無い場合だけを見る。単位は語全体の払いで数える。）python3 a2_prefix2.py WV PATH seed iters"""
import sys, random, math, os
from fast_inspect import analyse
from a2_anneal import core, WVS, PATHS, mutate, X
MAXLEN = int(os.environ.get('MAXLEN', '300'))


def sums(C):
    # 芯の中の高さ（x からの差）を追い、W₂ の r₁, r₀ を見つける
    h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    # W₂ の始まり: 芯の最後の部分 ['-','-','+','+','+','+'] の位置（s₂ = その直前の時刻）
    n = len(C); k = None
    for i in range(n - 6, -1, -1):
        if C[i:i + 6] == ['-', '-', '+', '+', '+', '+'] and hs[i] == 0: k = i; break
    s2 = k; r1 = s2 + 2; r0 = s2 + 3
    R2 = sum(hs[i] + 2 for i in range(0, r0)); R3 = sum(hs[i] + 3 for i in range(0, r1))
    return R2, R3


def cost(W, C, R2, R3):
    h = 0; hs = [0]
    for ch in W:
        h += 1 if ch == '+' else -1; hs.append(h)
        if h > X - 1: return 10**6
    if h != X - 2: return 10**6
    n = len(W)
    suf2 = {}; acc = 0; ok2 = ok3 = False
    acc2 = 0; acc3 = 0; m2 = m3 = 10**4
    for i in range(n - 1, -1, -1):
        acc2 += hs[i] - (X - 2); acc3 += hs[i] - (X - 3)
        if hs[i] == X - 2: m2 = min(m2, abs(acc2 - (-1 - R2)))
        if hs[i] == X - 3: m3 = min(m3, abs(acc3 - (-1 - R3)))
    w = ''.join(W + C) + '+' * 12
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    band = sum((4 if cnt[i] == 0 else (1 if cnt[i] == 1 else 0)) for i in range(n) if w[i] == '-' and X - 5 <= u[i] <= X - 1)
    cost.last = (band, m2, m3)
    return band + 2 * (min(m2, 60) + min(m3, 60)) + 10 * ((m2 > 0) + (m3 > 0))


if __name__ == '__main__':
    wv = WVS[int(sys.argv[1])]; path = PATHS[int(sys.argv[2])]; rng = random.Random(int(sys.argv[3])); iters = int(sys.argv[4])
    C = core(wv, path, 0); R2, R3 = sums(C)
    W = ['+'] * (X - 2); c = cost(W, C, R2, R3); best = (c, W[:])
    for it in range(iters):
        T = max(0.1, 6.0 * (1 - it / iters))
        W2 = mutate(W, rng)
        if len(W2) > MAXLEN: continue
        c2 = cost(W2, C, R2, R3)
        if c2 <= c or rng.random() < math.exp((c - c2) / T):
            W, c = W2, c2
            if c < best[0]: best = (c, W[:])
    cost(best[1], C, R2, R3)
    print('帯', cost.last[0], '差', cost.last[1], cost.last[2], 'WV', ''.join(wv), '道', ''.join(path), 'R2', R2, 'R3', R3, '最小', best[0], ''.join(best[1])[-100:], flush=True)
