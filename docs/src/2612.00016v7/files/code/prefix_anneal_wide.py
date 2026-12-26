# 17 の語の [294,298) を自由な前置き（同じ正味の高さの変化）に置き換えて、帯の合計を焼きなましで下げる
import sys, random, re, subprocess, math, time
w = open('cB_word17s.txt').read().strip(); import os; A = int(os.environ.get('A', 294))
net = sum(1 if c == '+' else -1 for c in w[A:298])
def score(p):
    v = w[:A] + p + w[298:]
    o = subprocess.run(['python3', 'code/cB_decompose.py', v], capture_output=True, text=True).stdout
    if 'Case B' not in o.split('\n')[0]: return None
    m = re.search(r'合計 (\d+)', o); return int(m.group(1)) if m else None
def ok(p):
    h = 0
    for c in p: h += 1 if c == '+' else -1
    return h == net
seed = int(sys.argv[1]); random.seed(seed); T0 = time.time()
p = sys.argv[2] if len(sys.argv) > 2 else w[A:298]
s = score(p); best = (s, p); temp = 3.0
while time.time() - T0 < float(sys.argv[3] if len(sys.argv) > 3 else 240):
    q = list(p); r = random.random()
    if r < 0.4 and len(q) >= 2:   # 隣り合う +- を入れ替え
        i = random.randrange(len(q) - 1); q[i], q[i+1] = q[i+1], q[i]
    elif r < 0.7:                  # +- の組を足す
        i, j = sorted(random.sample(range(len(q) + 1), 2)) if len(q) > 0 else (0, 0); q.insert(j, '-'); q.insert(i, '+')
        if random.random() < 0.5: q[i] = '-'; q[j+1] = '+'
    elif len(q) > 2:               # +- の組を消す
        a = [i for i, c in enumerate(q) if c == '+']; b = [i for i, c in enumerate(q) if c == '-']
        if a and b:
            for k in sorted([random.choice(a), random.choice(b)], reverse=True): del q[k]
    q = ''.join(q)
    if not ok(q) or len(q) > 120: continue
    sq = score(q)
    if sq is None: continue
    if sq <= s or random.random() < math.exp((s - sq) / temp):
        p, s = q, sq
        if s < best[0]: best = (s, p); print('更新', s, len(p), p, flush=True)
    temp = max(0.3, temp * 0.999)
print('最小', best[0], best[1], flush=True)
