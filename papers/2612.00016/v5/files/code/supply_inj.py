"""A の払いで使う一番早い証人 smin（高さ y−2）が、同じ高さ y の A 払いの下りどうしで重なることがあるか。
乱数の語と、重なりを増やす焼きなましで探す。"""
import random, math, sys

def charges(w):
    n = len(w); u = [0] * (n + 1); P = [0] * (n + 1)
    for i, ch in enumerate(w): P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (1 if ch == '+' else -1)
    first_key = {}; last_down = {}; pairs = []
    for t in range(n):
        first_key.setdefault((u[t], P[t] - t * u[t]), t)
        if w[t] == '+':
            q = u[t]; h = q - 1
            smin = first_key.get((h, P[t] - t * h + 1))
            if smin is not None and smin < t:
                a = last_down.get(q + 1)
                if a is not None: pairs.append((q + 1, smin, a))
        else:
            last_down[u[t]] = t
    return pairs

def shared(w):
    seen = {}; c = 0
    for y, s, a in charges(w):
        if (y, s) in seen and seen[(y, s)] != a: c += 1
        seen[(y, s)] = a
    return c

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
mx = 0
for _ in range(20000):
    w = ''.join(random.choice('+-') for _ in range(random.choice([30, 80, 200])))
    mx = max(mx, shared(w))
print('乱数の語での重なりの最大', mx)
w = list('+-' * 40); c = shared(''.join(w))
for it in range(100000):
    w2 = w[:]; i = random.randrange(len(w2)); w2[i] = '+' if w2[i] == '-' else '-'
    c2 = shared(''.join(w2))
    if c2 >= c or random.random() < math.exp((c2 - c) / max(0.05, 1 - it / 100000)):
        w, c = w2, c2
print('焼きなましでの重なりの最大', c, ''.join(w) if c else '')
