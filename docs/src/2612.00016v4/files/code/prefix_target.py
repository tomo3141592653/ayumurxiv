"""17 の語（cB_word17.txt）の s′ から後を固定し、s′ より前だけを焼きなます。目的: 帯の和を下げる。
払われていない W の下り（TARGETS、時刻は後半の中の位置で固定）について、A の証人の窓の和が −1 にどれだけ遠いかを減点にして、
整数計画が言う「s′ より前に証人を置けば払える」が実際に作れるかを探す。前の部分は高さ ≤ x−1（(a-iii): f_x > s′）。
python3 prefix_target.py seed iters"""
import sys, os, re, random, math, subprocess
import fast_inspect
w0 = open(os.environ.get('WFILE', '../cB_word17s.txt')).read().strip(); X = 15; SP = 298
TARGETS = [int(t) for t in os.environ.get('TARGETS', '298,305,307').split(',')]
pre, post = w0[:SP], w0[SP:]
offs = [t - SP for t in TARGETS]
env = dict(os.environ, GRP='1,2', SA='-5', SB='-1', NEED='16', CASE='J', ORD='1')
def cscore(w):
    o = subprocess.run(['./anneal_b1case_big', '0', '0', '0', '0', '4000', '1', '1'], env=dict(env, SEED_WORD=w), capture_output=True, text=True).stdout
    m = re.search(r'不足の最大 (-?\d+)', o); return int(m.group(1)) if m else -100
def tdist(w, n0):
    u, P, cnt, kind, first, T1t, T2 = fast_inspect.analyse(w); tot = 0
    for o in offs:
        d = n0 + o; h = u[d]
        if cnt[d] >= 1: continue
        r = next(t for t in range(d + 1, len(w)) if w[t] == '+' and u[t] == h - 1)
        best = 99
        for s in range(r):
            if u[s] == h - 2:
                best = min(best, abs(P[r] - P[s] - (r - s) * (h - 2) + 1))
        tot += min(best, 30)
    return tot
rng = random.Random(int(sys.argv[1])); iters = int(sys.argv[2]); LAM = float(os.environ.get('LAM', '0.3'))
def total(p):
    w = p + post; s = cscore(w)
    if s == -100: return -1000, s, 0
    td = tdist(w, len(p)); return s - LAM * td, s, td
def ok(p):
    y = 0
    for c in p:
        y += 1 if c == '+' else -1
        if y > X - 1 or y < -60: return False
    return y == X - 1
def mutate(p):
    p = list(p); n = len(p); op = rng.random()
    if op < 0.35 and n > 1:
        i = rng.randrange(n - 1)
        if p[i] != p[i + 1]: p[i], p[i + 1] = p[i + 1], p[i]
    elif op < 0.75:
        i = rng.randrange(n + 1); m = rng.randint(1, 10)
        p[i:i] = list(rng.choice(['-' * m + '+' * m, '+' * m + '-' * m, '-+' * m, '+-' * m]))
    elif n > 4:
        i = rng.randrange(n - 1); j = rng.randrange(i + 1, min(n, i + 30) + 1)
        if p[i:j].count('+') == p[i:j].count('-'): del p[i:j]
    return ''.join(p)
cur, cs, ctd = total(pre); best = (cs, pre, ctd); print('出発 和', 16 - cs, '遠さ', ctd, flush=True)
for it in range(iters):
    T = 2.0 * (1 - it / iters) + 0.05
    p2 = mutate(pre)
    if len(p2) > 1500 or not ok(p2): continue
    v, s, td = total(p2)
    if v >= cur or rng.random() < math.exp((v - cur) / T):
        pre, cur = p2, v
        if s > best[0] or (s == best[0] and td < best[2]):
            best = (s, p2, td); print('途中', it, '和', 16 - s, '遠さ', td, flush=True)
print('最良 和', 16 - best[0], '遠さ', best[2], '語', best[1] + post)
