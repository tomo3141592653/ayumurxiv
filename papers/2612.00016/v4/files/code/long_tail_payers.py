"""long_tail_insert.py と同じ3000本で、時刻329 の下りを払う上りの「最初の証人」の時刻と払い先を追う（12/16）。
使い方: uv run long_tail_payers.py"""
import random, collections as C
import block_swap_test as T, direct_cpsat_17 as D


def payees(w):
    """上りの時刻 → (払い先, A/B, 高さ q, 最初の証人の時刻)。fast_inspect.analyse と同じ規則。"""
    n = len(w); u = [0] * (n + 1); P = [0] * (n + 1)
    for i, c in enumerate(w):
        P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (1 if c == '+' else -1)
    fk = {}; da = {}; ld = {}; out = {}
    for t in range(n):
        q = u[t]; fk.setdefault((q, P[t] - t * q), t)
        if w[t] == '+':
            h = q - 1; s = fk.get((h, P[t] - t * h + 1))
            if s is not None and s < t:
                if q + 1 in ld:
                    out[t] = (ld[q + 1], 'A', q, s)
                else:
                    b = next((d for d in da.get(q - 1, []) if s <= d < t), None)
                    out[t] = (b, 'B', q, s)
        else:
            da.setdefault(q, []).append(t); ld[q] = t
    return u, out


free = open('direct_cpsat_17_F44_UB17.txt').read().split('\t')[1].split()[0]
v = free if free.startswith(T.HEAD) else T.HEAD + free
pad = lambda x: x + '+' * (len(x) - 280)
u, o = payees(pad(v))
pay = {t: r for t, r in o.items() if r[0] == 329}
print('元の払い手 {時刻: (払い先, 規則, q, 最初の証人)}', pay)
b = next(t for t, r in pay.items() if r[1] == 'B')
rng = random.Random(16); res = C.Counter(); second = C.Counter(); bad = 0; rule = C.Counter()
spots = [i for i in range(330, len(v) + 1) if u[i] >= 16]
for _ in range(3000):
    i = rng.choice(spots); m = rng.randint(8, 30); room = u[i] - 16
    while True:
        s = ['+'] * m + ['-'] * m; rng.shuffle(s); k = low = 0
        for c in s:
            k += 1 if c == '+' else -1; low = min(low, k)
        if low >= -room:
            break
    x = v[:i] + ''.join(s) + v[i:]
    ok = D.score(x, 15) is not None
    ux, o2 = payees(pad(x))
    t19 = next(t for t in range(len(ux) - 1) if ux[t] == 18 and ux[t + 1] == 19)
    f = o2.get(t19)
    rule[(ok, f is not None and f[0] == 329 and f[1] == 'B')] += 1
    r = o2.get(b + 2 * m)
    if r is None:
        key = '証人なし'
    else:
        sw = '証人<=329' if r[3] <= 329 else ('証人は挿入より前の330以後' if r[3] < i else ('証人は挿入の中' if r[3] < i + 2 * m else '証人は挿入より後'))
        to = 'なし' if r[0] is None else ('329' if r[0] == 329 else ('挿入の中' if i <= r[0] < i + 2 * m else 'ほか'))
        key = f'{r[1]} {sw} 払い先={to}'
    res[(ok, key)] += 1
    others = [(t, q[1], q[2], '挿入の中' if i <= t < i + 2 * m else ('語の外' if t >= len(x) else '語の中')) for t, q in o2.items() if q[0] == 329]
    if len(others) < 2 and ok:
        bad += 1
    if ok:
        second[tuple(sorted((a, qq, wh) for t, a, qq, wh in others))] += 1
for k, n in res.most_common(): print(n, 'Case B' if k[0] else '崩れる', k[1])
print('Case B が残る本で 329 を払う上りの組'); [print(n, k) for k, n in second.most_common(6)]
print('Case B なのに払い手が2本未満', bad)
print('(Case B が残る, 最初の 18→19 が 329 を B で払う)', dict(rule))
