"""A2 の残り二つの芯で ILP が安く払う区間 [w₃, w₂) の費用を、前置きと後ろを自由にして焼きなましで測る。
語 = 0 から自由な前置き P（0..x−1、終わりは x−3）+ 区間 D（x−3 から x−2 へ、Σ_D (u − (x−3)) ≤ −L）
     + 自由な後ろ Q（x−2 から始まり x−1 以下、終わりは x−1）+ x+3 までの登り。
D の中の帯（x−5..x−1）の下りの単位（払い無し 4、一つ 1、二つ 0）の合計の最小を探す。ILP はこの区間を 3 で払う。
python3 dive_free.py L seed iters"""
import sys, random, math, os
from fast_inspect import analyse
X = 40; MAXLEN = int(os.environ.get('MAXLEN', '360'))

def heights(start, seq):
    h = start; out = []
    for ch in seq: h += 1 if ch == '+' else -1; out.append(h)
    return out

def cost(P, D, Q, L):
    hp = heights(0, P); hd = heights(X - 3, D); hq = heights(X - 2, Q)
    pen = 0
    if (hp[-1] if hp else 0) != X - 3: pen += 50 * abs((hp[-1] if hp else 0) - (X - 3))
    if (hd[-1] if hd else X - 3) != X - 2: pen += 50 * abs((hd[-1] if hd else X - 3) - (X - 2))
    if (hq[-1] if hq else X - 2) != X - 1: pen += 50 * abs((hq[-1] if hq else X - 2) - (X - 1))
    pen += 50 * sum(1 for h in hp + hd + hq if h > X - 1 or h < 0)
    s = sum(h - (X - 3) for h in [X - 3] + hd[:-1])        # Σ_{[w₃, w₂)} (u − (x−3))
    pen += 3 * max(0, s + L)
    if pen: return 1000 + pen, s
    w = ''.join(P + D + Q) + '+' * 4
    u, Pp, cnt, kind, first, T1t, T2 = analyse(w)
    a = len(P); b = a + len(D)
    band = sum((4 if cnt[i] == 0 else (1 if cnt[i] == 1 else 0)) for i in range(a, b) if w[i] == '-' and X - 5 <= u[i] <= X - 1)
    return band, s

def mutate(parts, rng):
    parts = [p[:] for p in parts]
    k = rng.choice((0, 1, 1, 2)); p = parts[k]
    r = rng.random()
    if r < 0.35 or len(p) < 2:
        i = rng.randrange(len(p) + 1); p[i:i] = rng.choice((['-', '+'], ['+', '-']))
    elif r < 0.65:
        i = rng.randrange(len(p) - 1)
        if p[i] != p[i + 1]: del p[i:i + 2]
    elif r < 0.9:
        i = rng.randrange(len(p) - 1); p[i], p[i + 1] = p[i + 1], p[i]
    else:
        i = rng.randrange(len(p)); p[i] = '+' if p[i] == '-' else '-'
    return parts

if __name__ == '__main__':
    L = int(sys.argv[1]); seed = int(sys.argv[2]); iters = int(sys.argv[3])
    rng = random.Random(seed)
    dep = int(math.isqrt(L)) + 2
    parts = [['+'] * (X - 3), ['-'] * dep + ['+'] * (dep + 1), ['+']]
    c, s = cost(*parts, L); best = (c, s, parts)
    T = 3.0
    for it in range(iters):
        p2 = mutate(parts, rng)
        if sum(map(len, p2)) > MAXLEN: continue
        c2, s2 = cost(*p2, L)
        if c2 <= c or rng.random() < math.exp((c - c2) / T):
            parts, c, s = p2, c2, s2
            if c < best[0]: best = (c, s, [q[:] for q in parts])
        if it % 20000 == 0: print('途中', it, '最小', best[0], flush=True)
        T = max(0.05, 3.0 * (1 - it / iters))
    P, D, Q = best[2]
    print('L', L, 'seed', seed, '最小', best[0], '和', best[1], 'D', ''.join(D), '前置きの長さ', len(P), 'Q', ''.join(Q), flush=True)
