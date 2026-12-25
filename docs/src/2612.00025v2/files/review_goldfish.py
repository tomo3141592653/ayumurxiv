"""点検用（2026-12-25）: 金魚142断片の結論の感度。既存のファイルは読むだけで、標準出力にだけ書く。
(1) まとめ方・符号を変えたときの 2010年代の 否定:断定 (2) かたまりを単位にした再標本 (3) 閾値 6〜14語 (4) L2〜L3 の間の全部の組み合わせ"""
import csv, itertools, json, random
from collections import Counter, defaultdict
from math import comb
from goldfish_clusters import build, D, FORMULAS, WORKS, TEXTS
from raw_hits import clusters, pairs
from textsim import norm_words, longest_run
rows, cl = build()
N = [o["n"] for o in cl]
YEAR = {o["n"]: int(o["year_item"]) if o["year_item"] else None for o in cl}
ST = {}
for l in open(D / "stance_codex.jsonl", encoding="utf-8"):
    d = json.loads(l); ST[d["n"]] = d
STANCE = {n: ST[n]["stance"] for n in N}
WORK = {o["n"]: o["work"] for o in cl}; TEXT = {o["n"]: o["text"] for o in cl}
LOOSE = {o["n"]: o["text_loose"] for o in cl}; FORM = {o["n"]: o["formula"] for o in cl}
ITEM = {n: n for n in N}

def units(lab, stance=STANCE):
    g = defaultdict(list)
    for n in N: g[lab[n]].append(n)
    out = []
    for k, m in g.items():
        first = min(m, key=lambda n: (YEAR[n] or 9999, n))
        def vote(f):
            c = Counter(f(n) for n in m); t = max(c.values()); b = [v for v, x in c.items() if x == t]
            return b[0] if len(b) == 1 else f(first)
        out.append(dict(key=k, m=m, year=YEAR[first], stance=vote(lambda n: stance[n]), topic=vote(lambda n: ST[n]["topic"])))
    return out
def cell(us, dec, topic="memory"):
    return Counter(u["stance"] for u in us if u["topic"] == topic and u["year"] and u["year"] // 10 * 10 == dec)
def show(name, lab, stance=STANCE):
    us = units(lab, stance); a, b = cell(us, 2000), cell(us, 2010)
    print(f"  {name}: かたまり {len(us)} | 2010s 否定:断定 {b['denial']}:{b['assertion']} (n={sum(b.values())}) | 2000s 断定:比喩:否定 {a['assertion']}:{a['figurative']}:{a['denial']} (n={sum(a.values())})")
def merge(lab, *groups):
    lab = dict(lab)
    for g in groups:
        keys = {lab[i] for i in g}; t = sorted(map(str, keys))[0]
        for n in lab:
            if lab[n] in keys: lab[n] = t
    return lab
def split(lab, ids, name):
    lab = dict(lab)
    for i in ids: lab[i] = name
    return lab
LEV = [("L0", ITEM), ("L1", WORK), ("L2", TEXT), ("L2ゆるい", LOOSE), ("L3", FORM)]

print("## 1. 元の値"); [show(*x) for x in LEV]
print("## 2. まとめ方を変える（L2 から）")
show("90 と 95 をまとめる（11語一致）", merge(TEXT, [90, 95]))
show("雑学リストを 硬貨の系統 / jiffy の系統 に分ける", split(TEXT, [18, 19], "jiffy"))
show("37 を広告から外す（見えるのは They まで）", split(TEXT, [37], "x37"))
show("OpenStax を3冊の作品に分けたまま", {n: (WORK[n] if TEXT[n] == "openstax_urban_legend" else TEXT[n]) for n in N})
show("L3 に 124 を足す", merge(FORM, [124, 35]))
# 根拠は ia-hits.jsonl.gz の同じ件の別の断片。56 "studies have shown that goldfish have a memory span of at least three months"、
# 75 "You wouldn't get anything done! Fortunately, goldfish don't tend to" / "such a short memory span seem fishy to you?"、
# 73 は題（Myths busted!）だけ。139（年なし）"A goldfish's memory is not short… counted in months"。ほかの記憶の件も全部同じように見て、変わるのはこの4件
print("## 3. 符号を変える: 同じ本の別の断片・題から、本としては否定と読める件")
for lab_name, ch in [("56・75（別の断片が根拠）", [56, 75, 139]), ("56・73・75", [56, 73, 75, 139])]:
    s = dict(STANCE); s.update({n: "denial" for n in ch})
    for nm, lab in LEV: show(f"{lab_name} {nm}", lab, s)
print("## 4. いちばん大きいかたまりを除く（2010年代）")
for nm, lab in LEV[:3]:
    for drop in ["openstax_urban_legend"]:
        keep = [u for u in units(lab) if TEXT[u["m"][0]] != drop]; c = cell(keep, 2010)
        print(f"  {nm} から OpenStax の文を除く: 否定:断定 {c['denial']}:{c['assertion']}")
its = units(ITEM); cells = defaultdict(Counter)
for u in its:
    if u["topic"] == "memory" and u["year"] and 2010 <= u["year"] < 2020: cells[TEXT[u["m"][0]]][u["stance"]] += 1
base = Counter(); [base.update(c) for c in cells.values()]
r = sorted((( base["denial"] - c["denial"], base["assertion"] - c["assertion"]), k) for k, c in cells.items() if c["denial"] or c["assertion"])
print("  件で、文のかたまりを1つずつ除いたときの 否定:断定:", Counter(x[0] for x in r))

print("## 5. 不確かさ")
def binom2(k, n): return min(1, sum(comb(n, i) for i in range(n + 1) if comb(n, i) <= comb(n, k)) / 2 ** n)
def cp(k, n, a=.05):
    def cdf(k, p): return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
    def solve(f):
        lo, hi = 0., 1.
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid): lo = mid
            else: hi = mid
        return lo
    return (0 if k == 0 else solve(lambda p: 1 - cdf(k - 1, p) < a / 2)), (1 if k == n else solve(lambda p: cdf(k, p) > a / 2))
for d, a in [(10, 10), (5, 9), (3, 9), (12, 8), (5, 7), (13, 7), (8, 6), (6, 6)]:
    lo, hi = cp(d, d + a); print(f"  否定 {d}:断定 {a}: 否定の割合 {d/(d+a):.2f}（95% {lo:.2f}–{hi:.2f}）、半々に対する両側 p={binom2(d, d+a):.2f}")
rnd = random.Random(1225); B = 20000
def boot(stance):
    ut = units(TEXT, stance); ui = units(ITEM, stance); wt = units(WORK, stance)
    rec = defaultdict(lambda: [0] * 6)
    def add(us, off):
        for u in us:
            if u["topic"] == "memory" and u["year"] and 2010 <= u["year"] < 2020 and u["stance"] in ("denial", "assertion"):
                rec[TEXT[u["m"][0]]][off + (u["stance"] == "assertion")] += 1
    add(ui, 0); add(wt, 2); add(ut, 4)
    keys = sorted({TEXT[n] for n in N}); V = [rec[k] if k in rec else [0] * 6 for k in keys]
    sh = {"件": [], "作品": [], "文": [], "件−文": []}; ge = Counter(); zero = 0
    for _ in range(B):
        t = [0] * 6
        for v in rnd.choices(V, k=len(V)):
            for j in range(6): t[j] += v[j]
        if min(t[0] + t[1], t[2] + t[3], t[4] + t[5]) == 0: zero += 1; continue
        s = [t[0] / (t[0] + t[1]), t[2] / (t[2] + t[3]), t[4] / (t[4] + t[5])]
        for nm, x in zip(sh, [*s, s[0] - s[2]]): sh[nm].append(x)
        ge["件"] += t[0] >= t[1]; ge["作品"] += t[2] >= t[3]; ge["文"] += t[4] >= t[5]
    for nm, x in sh.items():
        x.sort(); q = lambda p: x[int(p * (len(x) - 1))]
        extra = f"、否定≥断定 の割合 {ge[nm]/len(x):.2f}" if nm in ge else ""
        print(f"    否定÷(否定+断定) {nm}: 中央 {q(.5):.2f}、95% {q(.025):.2f}〜{q(.975):.2f}{extra}")
    print("    分母が0で捨てた回:", zero)
print("  文のかたまり90個を単位に再標本", B, "回（元の符号）"); boot(STANCE)
s2 = dict(STANCE); s2.update({n: "denial" for n in (56, 73, 75, 139)}); print("  同（56・73・75・139 を否定に直した符号）"); boot(s2)

print("## 6. 閾値を変える")
W = {n: norm_words(rows[n - 1]["fragment"]) for n in N}
FR = {n: [rows[n - 1]["fragment"]] for n in N}
def union(edges, start):
    lab = dict(start)
    for a, b in edges:
        if lab[a] != lab[b]:
            o, t = lab[b], lab[a]
            for n in lab:
                if lab[n] == o: lab[n] = t
    return lab
H = pairs(TEXT)
run = {p: longest_run(W[p[0]], W[p[1]])[0] for p in itertools.combinations(N, 2)}
for k in range(6, 15):
    show(f"A 手の L2 のうち {k}語以上つながる組だけ残す（L1 は保つ）", union([p for p in sorted(H) if run[p] >= k], WORK))
for k in range(6, 15):
    show(f"B L1 の上に機械で {k}語以上を全部つなぐ", union([p for p, r in run.items() if r >= k], WORK))
for k in (8, 10, 12, 14): show(f"C 機械だけ {k}語（L1 も使わない）", clusters(FR, k))
print("## 7. L2 と L3 の間: ゆるい2つと決まり文句（7つ＋124）を足す/足さないの全部")
steps = [[1, 35], [38, 41]] + [m for m in FORMULAS.values()] + [[124, 35]]
seen = Counter(); sizes = []; s00 = Counter()
for mask in itertools.product([0, 1], repeat=len(steps)):
    lab = merge(TEXT, *[g for g, on in zip(steps, mask) if on]); us = units(lab)
    c = cell(us, 2010); a = cell(us, 2000); seen[(c["denial"], c["assertion"])] += 1; s00[(a["assertion"], a["figurative"])] += 1; sizes.append(len(us))
print("  組み合わせ", 2 ** len(steps), "かたまりの数", min(sizes), "〜", max(sizes)); print("  2010s 否定:断定", dict(seen)); print("  2000s 断定:比喩", dict(s00))
# 決まり文句の中を任意に割る（作品は割らない）: 無作為に
seen = Counter(); s00 = Counter(); tx = {k: sorted({TEXT[n] for n in m}) for k, m in FORMULAS.items()}
for _ in range(20000):
    lab = dict(TEXT)
    for k, ts in tx.items():
        parts = {t: rnd.randrange(rnd.randint(1, len(ts))) for t in ts}
        for n in N:
            if TEXT[n] in parts: lab[n] = (k, parts[TEXT[n]])
    us = units(lab); c = cell(us, 2010); a = cell(us, 2000); seen[(c["denial"], c["assertion"])] += 1; s00[a["assertion"] - a["figurative"]] += 1
print("  決まり文句の中を無作為に割る2万通り: 2010s 否定:断定", dict(seen), " 2000s 断定−比喩", dict(sorted(s00.items())))

print("## 8. 元の論文の、表6に無い数")
for nm, lab in LEV[:3]:
    us = units(lab); t = Counter(u["topic"] for u in us); at = Counter(u["stance"] for u in us if u["topic"] == "attention")
    dm = [u for u in us if u["topic"] == "memory" and u["year"]]
    c9 = cell(us, 1990); ay = min(u["year"] for u in us if u["topic"] == "attention" and u["year"])
    print(f"  {nm}: 記憶 {t['memory']}・注意 {t['attention']} | 注意の型 {dict(at)} | 記憶で年あり {len(dm)} | 1990s {dict(c9)} | 2000s 断定+比喩 {cell(us,2000)['assertion']+cell(us,2000)['figurative']}/{sum(cell(us,2000).values())} | 2020s n={sum(cell(us,2020).values())} | 注意の初出 {ay}")
print("## 9. 文のかたまりの年代に件を寄せた膨らみ（分子も同じかたまりの件）")
c = defaultdict(lambda: [0, 0])
for u in units(TEXT):
    d = u["year"] // 10 * 10 if u["year"] else None; c[d][0] += len(u["m"]); c[d][1] += 1
print("  ", {d: f"{a}/{b}={a/b:.2f}" for d, (a, b) in sorted(c.items(), key=lambda x: x[0] or 9999)})
M12 = pairs(clusters(FR, 12)); miss = H - M12
print("## 10. 12語で取りこぼした組", len(miss), "/", len(H), Counter(TEXT[a] for a, b in miss))
