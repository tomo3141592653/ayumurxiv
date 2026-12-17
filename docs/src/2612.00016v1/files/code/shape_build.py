"""(C) Case B fxpre の「短い形」を語に組めるかを探す。s′ から後は形から手で組み、s′ より前だけを焼きなます。
枠の外の語にも「満たしていない条件の数」で点を付け、枠へ近づけるようにする（anneal_b1case の枠は語がまばらで動けないため）。
python3 shape_build.py "<W の高さ列（L 番号）>" k seed iters
  W の高さ列: s′ から f̃−1 まで（両端 1）。k: [f̃, d) の x, x+1 の往復の回数。"""
import sys, os, re, random, math, subprocess
import fast_inspect
X = 16
K = [int(t) for t in sys.argv[1].split()]; k = int(sys.argv[2]); rng = random.Random(int(sys.argv[3])); iters = int(sys.argv[4])
def steps(hs):
    return ''.join('+' if b > a else '-' for a, b in zip(hs, hs[1:]))
# s′ から後（x からの差で書く）。W → f̃(x) → 往復 k 回 → d₀ → 戻り → τ₀ → x+2 → d₁ → 戻り → τ₁ → x+3 → d₂ → 戻り → x+4 → 上へ
post_h = [-j for j in K] + [0] + [1, 0] * k + [-1, 0, 1, 2, 1, 0, 1, 2, 3, 2, 1, 2]
TAILR = int(os.environ.get('TAILR', '0'))   # d₂ の前に x+2, x+3 の往復を足して R を増やす
if TAILR:
    i = len(post_h) - 2   # d₂（x+2 → x+1）の直前の x+2 の後ろ
    post_h = post_h[:i] + [3, 2] * TAILR + post_h[i:]
post_h += [3, 4] + list(range(5, 20))
post = steps(post_h)
env = dict(os.environ, GRP='1,2', SA='-5', SB='-1', NEED='16', CASE='J', ORD='1', FXPRE='1')
def cscore(w):
    o = subprocess.run(['./anneal_b1case_fx', '0', '0', '0', '0', '3000', '1', '1'], env=dict(env, SEED_WORD=w), capture_output=True, text=True).stdout
    m = re.search(r'不足の最大 (-?\d+)', o); return int(m.group(1)) if m else -100
def wit(u, P, t, h):
    for s in range(t):
        if u[s] == h and P[t] - P[s] - (t - s) * h == -1: return s
    return None
# 後半の中の d₀, d₁, d₂ の位置（後半は固定なので一度だけ求める）
_ph = post_h
def _pos(seq, i0, val_from, val_to):
    for i in range(i0, len(seq) - 1):
        if seq[i] == val_from and seq[i + 1] == val_to: return i
I_D0 = _pos(_ph, len(K), 0, -1)
I_D1 = _pos(_ph, I_D0, 1, 0)
I_D2 = _pos(_ph, I_D1 + 2, 2, 1)
def dist(u, P, t, h, lo=0, hi=None):
    """[lo, hi) の中の高さ h の時刻 s について |Σ_{[s,t)}(u − h) + 1| の最小（窓の和が −1 にどれだけ遠いか）"""
    hi = t if hi is None else hi; best = 10**6
    for s in range(lo, hi):
        if u[s] == h:
            d = abs(P[t] - P[s] - (t - s) * h + 1)
            if d < best: best = d
    return min(best, 50)
def viol(w):
    u, P, cnt, kind, first, T1t, T2 = fast_inspect.analyse(w)
    n0 = len(w) - len(post); d0, d1, d2 = n0 + I_D0, n0 + I_D1, n0 + I_D2
    v = 0
    for h, d in ((X, d0), (X + 1, d1), (X + 2, d2)):
        if T1t.get(h) != d:
            v += 3 + dist(u, P, d + 1, h - 2)          # A の証人の窓の遠さ
            if 'B' not in kind[d]: v += 3
    v += 5 * sum(1 for h in range(X - 7, X + 3) if h in T2)
    if v: return v
    tau = first.get(X + 2, 10**9) - 1; t1 = first.get(X + 3, 10**9) - 1; t2 = first.get(X + 4, 10**9) - 1
    if not (d0 < tau < d1 < t1 < d2 < t2): v += 5
    s2 = wit(u, P, d2 + 1, X)
    if s2 is None or not (s2 < max(d1, tau)): v += 2 + dist(u, P, d2 + 1, X, 0, max(d1, tau))
    sp = wit(u, P, d1 + 1, X - 1)
    if sp is None or not (sp < d0 and first[X] < sp): v += 3
    return v
def total(pre):
    w = pre + post; v = viol(w)
    return (cscore(w) if v == 0 else -100) - 2 * v, v
def ok(p):
    y = 0
    for c in p:
        y += 1 if c == '+' else -1
        if y > X or y < -10: return False
    return y == X - 1
def mutate(p):
    p = list(p); n = len(p); op = rng.random()
    if op < 0.4 and n > 1:
        i = rng.randrange(n - 1)
        if p[i] != p[i + 1]: p[i], p[i + 1] = p[i + 1], p[i]
    elif op < 0.75:
        i = rng.randrange(n + 1); m = rng.randint(1, 7)
        p[i:i] = list(rng.choice(['-' * m + '+' * m, '+' * m + '-' * m, '-+' * m, '+-' * m]))
    elif n > 4:
        i = rng.randrange(n - 1); j = rng.randrange(i + 1, min(n, i + 24) + 1)
        if p[i:j].count('+') == p[i:j].count('-'): del p[i:j]
    return ''.join(p)
pre = os.environ.get('PRE') or ('+' * X + '-')
cur, cv = total(pre); best = (cur, pre, cv); print('出発', cur, '違反', cv, flush=True)
for it in range(iters):
    T = 4.0 * (1 - it / iters) + 0.1
    p2 = mutate(pre)
    if len(p2) > int(os.environ.get("PMAX", "160")) or not ok(p2): continue
    s, v = total(p2)
    if s >= cur or rng.random() < math.exp((s - cur) / T):
        pre, cur = p2, s
        if s > best[0]: best = (s, p2, v); print('途中', it, '点', s, '違反', v, '和' if v == 0 else '', 16 - s if v == 0 else '', flush=True)
print('最良 点', best[0], '違反', best[2], '和', (16 - best[0]) if best[2] == 0 else None, '語', best[1] + post)
