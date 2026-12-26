"""realize_ex.py の語の前に、x−6 以下だけを歩く前置きを付けて和を下げる（焼きなまし）。使い方: realize_pre.py 続け方のファイル 種 秒 [E=5]。前置き = x−6 から始まる谷の列（各谷: 深さ d と、底での往復 p）"""
import sys, re, random, time, itertools
from realize_ex import words
sys.path.insert(0, "../b3"); from common import full
R = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); E = int(sys.argv[4]) if len(sys.argv) > 4 else 5   # 和を取る区間 [x−E, x]。E > 5 のときは x−4 も送り手とする
cores = set()
for line in open(sys.argv[1]):
    if not line.startswith("生き残り cost") or "x^D" not in line: continue
    tr = line.split("cost=")[1].split(" ", 1)[1].split("|")[0]; n = tr.count("[~]"); rng = re.findall(r"z(\d+)∈\[(\d+),(-?\d+)\]", line); eq = line.split("|")[2:]
    for z in itertools.product(*[range(int(l), int(u) + 1) for _, l, u in rng]):
        if any(int(re.match(r"\s*(-?\d+)", e)[1]) + sum(int(c) * z[int(i)] for c, i in re.findall(r"([+-]\d+)z(\d+)", e)) for e in eq): continue
        for w in words(tr, [(z[2 + 2 * i], z[2 + 2 * i] + 2 * z[3 + 2 * i]) for i in range(n)], z[0] + z[1], range(0, 7)): cores.add(w)
cores = sorted(cores); print("芯の語", len(cores))
def pre(g): return "".join("-" * d + "+-" * p + "+" * d for d, p in g) + "+"   # x−6 から。最後に x−5 へ
def ev(g, w):
    v = pre(g) + w; x = 6
    vv, u, P, cn, kind, first, T1, T2, c = full(v); s = sum(c[h] - 2 * ((h - 1) in T2) for h in range(x - E, x + 1)); miss = sum(x + k not in T1 for k in ((-4, -2, 0, 1) if E > 5 else (-2, 0, 1))) + (x - 1 in T1)
    return s + 15 * miss, s, miss, v, sorted(t - x for t in T1), sorted(t - x for t in T2), [c[h] - 2 * ((h - 1) in T2) for h in range(x - E, x + 1)]
import math; best = None; t0 = time.time(); n = 0
while time.time() - t0 < T:
    g = [(R.randint(1, 4), R.randint(0, 4)) for _ in range(R.randint(1, 10))]; w = R.choice(cores); e = ev(g, w); tmp = 4.0
    for k in range(1500):
        if time.time() - t0 > T: break
        h = list(g); y = w; q = R.random()
        if q < .25: h.insert(R.randint(0, len(h)), (R.randint(1, 5), R.randint(0, 5)))
        elif q < .45 and len(h) > 1: h.pop(R.randrange(len(h)))
        elif q < .9: i = R.randrange(len(h)); d, p = h[i]; h[i] = (max(1, d + R.randint(-1, 1)), max(0, p + R.randint(-2, 2)))
        else: y = R.choice(cores)
        f = ev(h, y); n += 1; tmp = max(.3, tmp * .997)
        if f[0] <= e[0] or R.random() < math.exp((e[0] - f[0]) / tmp): g, w, e = h, y, f
        if best is None or e[0] < best[0]: best = e
print(n, "回 最小", best)
