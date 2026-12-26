"""back1ex の順 R の続け方（x^D）を語に起こし、定義どおりに採点する。道筋は右から左の高さの列。深い束 [~] は (j,b) の形を全部、d_x の後は上がって x+1, x+2 の間を m 往復"""
import sys, re, itertools
sys.path.insert(0, "../b3")
from common import full
from functools import lru_cache
@lru_cache(None)
def deep(j, b, lim=400):
    """x−6 から始まり終わる、x−6 以下の道（文字列）で下り j、面積 b"""
    out = set()
    def rec(d, down, area, s):
        if len(out) >= lim or down > j or area > b: return
        if d == 0 and down == j and area == b: out.add(s)
        if down < j: rec(d + 1, down + 1, area + d + 1, s + "-")
        if d > 0: rec(d - 1, down, area + d - 1, s + "+")
    rec(0, 0, 0, ""); return sorted(out)
def words(tr, blocks, a, ms):
    t = [z for z in tr.split() if z != "x^D"]; H = [("h", 0)]; k = 0; H += [("h", z) for _ in range(a) for z in (1, 0)]
    for z in t:
        if z == "[~]": H.append(("D", k)); k += 1
        elif z == ".": H.append(("D", None))
        else: H.append(("h", int(re.match(r"-?\d+", z)[0])))
    H = H[::-1]
    for ch in itertools.product(*[deep(*b) for b in blocks]):
        w = ""; i = 0; h = None
        for kind, v in H:
            if kind == "h":
                if h == "D": w += "+"
                elif h is not None: w += "+" if v > h else "-"
                h = v
            else: w += "-" + ("" if v is None else ch[v]); h = "D"
        for m in ms: yield w + "-+" + "+" + "+-" * m + "+++"
def score(w, x):
    v, u, P, cn, kind, first, T1, T2, c = full(w); return (sum(c[h] - 2 * ((h - 1) in T2) for h in range(x - 5, x + 1)), sorted(t - x for t in T1), sorted(t - x for t in T2), [c[h] - 2 * ((h - 1) in T2) for h in range(x - 5, x + 1)])
if __name__ == "__main__":
    best = {}
    for line in open(sys.argv[1]):
        if not line.startswith("生き残り cost") or "x^D" not in line: continue
        tr = line.split("cost=")[1].split(" ", 1)[1].split("|")[0]; n = tr.count("[~]"); rng = re.findall(r"z(\d+)∈\[(\d+),(-?\d+)\]", line); eq = [e for e in line.split("|")[2:]]
        rs = [range(int(l), int(u) + 1) for _, l, u in rng]
        for z in itertools.product(*rs):
            if any(int(re.match(r"\s*(-?\d+)", e)[1]) + sum(int(c) * z[int(i)] for c, i in re.findall(r"([+-]\d+)z(\d+)", e)) for e in eq): continue
            for w in words(tr, [(z[2 + 2 * i], z[2 + 2 * i] + 2 * z[3 + 2 * i]) for i in range(n)], z[0] + z[1], range(0, 9)):
                s = score(w, 5); ok = {0, 1, -2} <= set(s[1]) and -1 not in s[1]
                key = (tr[:0], ok, s[0])
                if ok and (s[0], len(w)) < best.get("r", ((99, 0),))[0][:2]: best["r"] = ((s[0], len(w)), s, w)
                if not ok: best["x"] = best.get("x", 0) + 1
    print("送り手がそろわない語の数", best.get("x")); print("本物で最小", best.get("r"))
