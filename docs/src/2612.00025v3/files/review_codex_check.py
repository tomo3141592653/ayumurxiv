"""codex の査読（2026-12-26、v3 の原稿）への計算。1: サルの両読み手がそろって見た83版で、枠ごとの順位を作品・一人目の文・二人目の文・裁定の文で並べる。
2: 年代ごとに、その年代に現れた文（年代の中で一度ずつ数える）と、その年代に初めて現れた文を並べる。標準出力だけ。"""
import contextlib, io
from collections import Counter, defaultdict
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    import parables_final as P
import goldfish_final as G
from coder2.compare import load
F, V, Y = P.F, P.V, P.Y; H = Path(__file__).resolve().parent
key = {r["id"]: r["vid"] for r in load(H / "coder2/monkey_key.csv")}
two = {key[r["id"]]: r["text"] for r in load(H / "coder2/monkey_labels.csv")}
def grp(lab, ids):
    g = defaultdict(list)
    for v in ids: g[lab[v]].append(F.by[v])
    return list(g.values())
print("## 1 サル。値はかたまりの最早の版（かっこは多数決）")
LAB = [("作品", {v: v for v in two}), ("一人目", P.root), ("二人目", two), ("裁定", P.new)]
for s in ("M_punish_target", "M_reaction", "M_apparatus"):
    print(" ", s)
    for nm, lab in LAB:
        g = grp(lab, two); a = Counter(v for m in g for v in F.codes(min(m, key=lambda r: (Y(r), r["vid"]))).get(s, ()))
        b = Counter(filter(None, (V.vote(m, lambda r: F.codes(r).get(s, set()), Y) for m in g)))
        print(f"    {nm} {len(g)}:", ", ".join(f"{v} {a[v]}({b[v]})" for v in dict(a.most_common(4)) | dict(b.most_common(3))))
def tab(items):   # (年, かたまり) の並び。年なしは別
    seen, first = defaultdict(set), {}; n = Counter()
    for y, k in items: d = y // 10 * 10; n[d] += 1; seen[d].add(k); first[k] = min(first.get(k, 9999), y)
    new = Counter(y // 10 * 10 for y in first.values())
    return {d: (n[d], len(seen[d]), new[d]) for d in sorted(n)}
print("## 2 年代: 件か作品 / その年代に現れた文 / その年代に初めて現れた文")
A = G.A["text"]; W = G.A["work"]
print("  金魚 件", tab([(G.YA[n], A[n]) for n in G.N if G.YA[n]]))
wy = {}
for n in G.N:
    if G.YA[n]: wy[W[n]] = min(wy.get(W[n], 9999), G.YA[n])
print("  金魚 作品", tab([(y, A[next(n for n in G.N if W[n] == w)]) for w, y in wy.items()]))
for s in ("frog", "monkey", "elephant"): print(" ", s, tab([(Y(r), P.new[r["vid"]]) for r in F.rows if r["story"] == s]))
print("  金魚 記憶、その年代に現れた文の型（文ごと、その年代の件だけの多数決。符号は元/本）")
for d in (2000, 2010):
    for nm, S in (("元", G.FRAG), ("本", G.BOOK)):
        g = defaultdict(list)
        for n in G.N:
            if G.YA[n] and G.YA[n] // 10 * 10 == d and G.ST[n]["topic"] == "memory": g[A[n]].append(n)
        c = Counter()
        for m in g.values():
            q = Counter(S[n] for n in m); t = max(q.values()); c[next(S[n] for n in sorted(m, key=lambda n: (G.YA[n], n)) if q[S[n]] == t)] += 1
        print("   ", d, nm, sum(c.values()), dict(c))
