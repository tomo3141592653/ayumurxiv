"""解説スライドの図のデータを out/ から作る（標準出力に JSON）。論文の表の値との照合は標準エラーに出す。"""
import json, math, re, sys
from pathlib import Path
import numpy as np
O = Path(__file__).parent / "out"
say = lambda *a: print(*a, file=sys.stderr)

def levels(*names):
    """段 → 頂点数・総数・最大桁数。後に渡した記録の段を足していく"""
    d = {0: (1, 1, 1)}
    for nm in names:
        for l in open(O / nm):
            m = re.match(r"L (\d+) n (\d+) total (\d+) mind \d+ maxd (\d+)", l)
            if m: d[int(m[1])] = (int(m[2]), int(m[3]), int(m[4]))
    assert sorted(d) == list(range(len(d))), names
    return [d[i] for i in range(len(d))]

out = {}
# 段ごとの頂点数
for b in (7, 17):
    L = levels(f"r{b}.log", f"q{b}.log")
    n = [x[0] for x in L]
    assert n[-1] == 0 and sum(n) == L[-1][1]
    w = max(n)
    say(f"b={b}: 高さ {len(n)-2}, 頂点 {sum(n)}, 最大 {w}（段 {n.index(w)}）, 最後 {n[-2]}個 {L[-2][2]}桁")
    out[f"n{b}"] = n[:-1]

# 10進の木（段4まで）
dsum = lambda n: sum(map(int, str(n)))
def kids(m):
    r, x = [], 2
    while x <= 9 * (len(str(m)) + len(str(x))):
        if dsum(m * x) == x: r.append(m * x)
        x += 1
    return r
DEP = 4
def tree(m, d): 
    k = kids(m)
    return [m, [tree(c, d + 1) for c in k]] if d < DEP else [m, len(k)]
out["t10"] = tree(1, 0)
lv, cnt = [1], []
for _ in range(DEP + 1): lv = [c for m in lv for c in kids(m)]; cnt.append(len(lv))
say("10進の段1〜5:", cnt, " 記録:", [x[0] for x in levels("p10.log")][1:6])

# 祖の数 F: 段 t で印 t の付いた頂点の数
def founders(nm):
    r = {}
    for l in open(O / nm):
        p = l.split(); t = int(p[0])
        for q in p[2:]:
            e, c = q.split(":")
            if int(e) == t: r[t] = int(c)
    return r
say("F:", {b: (sum(founders(f"tag{b}.tag").values()), max(founders(f"tag{b}.tag"))) for b in (3,4,5,6,8,9,10,12,14,17,18,7,11,13,15,16)})
out["f7"] = founders("tag7.tag"); out["f17"] = founders("tag17.tag"); out["f10"] = founders("tag10.tag")
last = open(O / "tag7.tag").read().strip().splitlines()[-1]; say("b=7 段300:", last)

# 根 199, 289, 379（類1）
for a in (199, 289, 379):
    f = founders(f"tag10_a{a}.tag"); n = [x[0] for x in levels(f"tag10_a{a}.log")]
    say(f"根{a}: F {sum(f.values())}（段 {max(f)} まで） 段数 {len(n)-1} 段150 {n[150] if len(n) > 150 else '-'} 末尾 {n[-2:]}")
    out[f"a{a}"] = [x for x in n[:151] if x]
out["a1"] = [x[0] for x in levels("p10.log")][:151]

# 子の平均（表4）
mc = {}
for l in open(O / "mc_sweep.txt"):
    p = l.split()
    if int(p[1]) == 0: mc.setdefault(p[0], []).append([int(p[2]), float(p[4]), float(p[6])])
for v in mc.values(): v.sort()
out["mc"] = mc
for d in (20, 40):
    say("ε·D·ln b の平均 d=%d:" % d, round(np.mean([(m - 1) * (dd + math.log((int(b)-1)*dd/2, int(b))) * math.log(int(b)) for b, v in mc.items() for dd, m, _ in v if dd == d]), 2))

# 高さの分布（表3）
H, T = [], []
for l in open(O / "roots_b10_founders.txt"):
    p = l.split()
    if l[0] == "#" or p[1] in ("cls1", "inf") or p[4] == "-": continue
    H.append(int(p[1])); T.append([int(x) for x in p[4].split(",")])
H = np.array(H); say("木", len(H), "祖", sum(map(len, T)), [sum(t.count(k) for t in T) for k in (0, 1, 2)])
D = np.load(O / "D_roots10.npy"); S2 = 0.93
from collections import Counter
kinds = Counter(tuple(sorted(t)) for t in T)
def pred(kap, hs):
    m = 1 + kap / (D * math.log(10)); r = []
    def p(t, h):
        if h <= t: return 1.0
        mu = np.concatenate([[1.0], np.cumprod(m[t:h])])
        return min(1.0, 1 / (1 / mu[-1] + S2 / 2 * np.sum(1 / mu[:-1])))
    for h in hs:
        c = {t: p(t, h) for t in (0, 1, 2)}
        r.append(sum(k * (1 - math.prod(1 - c[t] for t in ts)) for ts, k in kinds.items()) / len(H))
    return r
tab = [5, 10, 20, 50, 100, 200, 400, 800]
ob = [float(np.mean(H >= h)) for h in tab]
say("実測", [round(x, 3) for x in ob])
for k in (0, .7, 1, 2): say("κ", k, [round(a / b, 2) for a, b in zip(pred(k, tab), ob)])
grid = sorted({int(round(5 * 160 ** (i / 48))) for i in range(49)})
out["hgrid"] = grid
out["hobs"] = [round(float(np.mean(H >= h)), 5) for h in grid]
for k, nm in ((0, "k0"), (.7, "k07"), (1, "k1")): out[nm] = [round(x, 5) for x in pred(k, grid)]
out["htab"] = [[h, round(o, 4)] for h, o in zip(tab, ob)]
print(json.dumps(out, separators=(",", ":")))
