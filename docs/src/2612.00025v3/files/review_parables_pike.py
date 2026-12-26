"""点検用（2026-12-25）: 寓話とカマスを、元の版の値でなくかたまりの多数決で数え直す（同数は枠を埋めた最早の版）。
元の論文の、件数に基づく文も L1・L2 で数え直す。生の検索結果の膨らみも出す。標準出力だけ。
注意: import した fables_analyze.py が fables_clusters.csv を書き直す（中身は同じ）。点検ではフォルダの写しの中で走らせた。"""
import contextlib, io, json, re, os
from collections import Counter, defaultdict
with contextlib.redirect_stdout(io.StringIO()):
    import fables_analyze as F
    import pike_analyze as K
from raw_hits import clusters
from pathlib import Path
def vote(rs, get, year):
    """rs: かたまりの版。get(r) は値の集合（空＝見えない）。多数決、同数は最早"""
    c = Counter(); first = {}
    for r in sorted(rs, key=year):
        for v in get(r): c[v] += 1; first.setdefault(v, year(r))
    if not c: return None
    t = max(c.values()); return min((v for v in c if c[v] == t), key=lambda v: first[v])
Y = lambda r: int(r["year"])
print("## 1. 寓話: 枠の値の数 L1 / L2 元の版 / L2 多数決 / 写しも元も無視して値を1つでも持てば数える（合併）、初出")
for story in ["frog", "monkey", "elephant"]:
    R = [r for r in F.rows if r["story"] == story]; G = [v for k, v in F.groups.items() if F.by[k]["story"] == story]
    for s in sorted({k for r in R for k, v in F.codes(r).items() if v}):
        g = lambda r: F.codes(r).get(s, set())
        l1 = Counter(v for r in R for v in g(r))
        if sum(l1.values()) < 5: continue
        root = Counter(v for m in G for v in g(min(m, key=Y))) if False else Counter(v for k in F.groups if F.by[k]["story"] == story for v in g(F.by[k]))
        maj = Counter(); fy = {}; f1 = {}
        for r in R:
            for v in g(r): f1[v] = min(f1.get(v, 9999), Y(r))
        for m in G:
            v = vote(m, g, Y)
            if v: maj[v] += 1; fy[v] = min(fy.get(v, 9999), min(Y(r) for r in m if v in g(r)))
        uni = Counter(v for m in G for v in set().union(*[g(r) for r in m]))
        mv = {v: (f1[v], fy.get(v)) for v in f1 if fy.get(v) != f1[v]}
        print(f"  {s}: " + "; ".join(f"{v} {l1[v]}/{root[v]}/{maj[v]}/{uni[v]}" for v, _ in l1.most_common(4)) + (f"  初出（多数決）が動く {mv}" if mv else ""))
print("## 2. カエルの熱い側（多数決）")
for lab in ["元の版", "多数決"]:
    t = Counter()
    for k, m in F.groups.items():
        if F.by[k]["story"] != "frog": continue
        m = [r for r in m if not r["caveat"].startswith("年")]
        if not m: continue
        v = F.hotval(F.by[k]) if lab == "元の版" else vote(m, lambda r: {F.hotval(r)} - {None}, Y)
        if v: t[("〜1966" if min(map(Y, m)) <= 1966 else "1967〜", v)] += 1
    print(" ", lab, dict(t))
early = [(r["vid"], r["year"], F.hotval(r), r["surface_match"]) for r in F.rows if r["story"] == "frog" and int(r["year"]) <= 1966 and F.hotval(r)]
print("  1966年までで熱い側を持つ版:", early)
print("## 3. サルの系統の数（元の論文 §3.9。拡張前の58版と全86版）")
def raw(r, s): return F.codes(r).get(s, set())
for nm, R in [("58版", [r for r in F.rows if r["story"] == "monkey" and not r.get("ext")]), ("86版", [r for r in F.rows if r["story"] == "monkey"])]:
    ids = {r["vid"] for r in R}
    for lv in ["L1", "L2"]:
        gs = [[r] for r in R] if lv == "L1" else [[r for r in m if r["vid"] in ids] for m in F.groups.values() if any(r["vid"] in ids for r in m)]
        out = []
        for num in ["4", "5"]:
            u = [{s: vote(m, lambda r: raw(r, s), Y) for s in ("M_number", "M_enclosure", "M_apparatus")} for m in gs]
            u = [x for x in u if x["M_number"] == num]
            out.append(f"{num}匹 {len(u)}: 囲い {dict(Counter(x['M_enclosure'] for x in u))} 装置 {dict(Counter(x['M_apparatus'] for x in u))}")
        print(" ", nm, lv, " | ".join(out))
print("## 4. 写しの数え方")
big = [r for r in F.rows if F.f(r["vid"]) == F.f("F1895")]
print("  Scripture–Scott のかたまり:", len(big), "うち元の版1、1900–1939年", sum(1900 <= Y(r) < 1940 for r in big))
fr = [r for r in F.rows if r["story"] == "frog" and 1900 <= Y(r) < 1940]
print("  カエル 1900–1939: 版", len(fr), "、年を最早に寄せた文", len({F.f(r['vid']) for r in fr if 1900 <= int(F.by[F.f(r['vid'])]['year'])}), "、その年代の版が属するかたまり", len({F.f(r['vid']) for r in fr}))
for a, b in [("F1986Ti", "F1983Ti")]: print("  same_author で寄せていない版:", a, F.by[a]["surface_match"] or "（surface_match なし）", F.by[a].get("note"))
print("## 5. カマス: 元の版 / 多数決")
for modes in [set(), {"quote", "copy"}]:
    g = K.cluster(modes); ky = lambda f: K.year(f) or 9999
    for col in ["starvation", "human_lesson"]:
        for lab in ["元の版", "多数決"]:
            t = Counter(); fst = []
            for k, m in g.items():
                ms = [K.by[i] for i in m]; y = min(map(ky, ms))
                v = K.yn(K.by[k][col]) if lab == "元の版" else (vote(ms, lambda f: {K.yn(f[col])} - {"?"}, ky) or "?")
                t[(K.per(None if y == 9999 else y), v)] += 1
                if v == "yes": fst.append(min(ky(f) for f in ms if K.yn(f[col]) == "yes"))
            print(f"  {len(g)} {col} {lab}: " + ", ".join(f"{p} {t[(p,'yes')]}:{t[(p,'no')]}:{t[(p,'?')]}" for p in ["〜1899", "1900–49", "1950〜"]) + f" 初出 {min(fst)}")
full = [f for f in K.F if f["read"].startswith("R") and K.year(f) and K.year(f) < 1952]
g = K.cluster({"quote", "copy"}); inv = {i: k for k, m in g.items() for i in m}
print("  1952年より前の全文で読んだ語り直し:", len(full), "餓死", Counter(K.yn(f["starvation"]) for f in full), "文", len({inv[f['id']] for f in full}))
d = [f for f in K.F if K.year(f)]
print("  年ありで1929年より前:", sum(K.year(f) < 1929 for f in d), "/", len(d), " 文:", len({inv[f['id']] for f in d if K.year(f) < 1929}), "/", len({inv[f['id']] for f in d}))
print("## 6. 寓話の生の検索結果（12語、断片全部）")
A = F.ROOT / "ayumu-lab/research/animal-parables"
for nm in ["frog", "monkey", "elephant"]:
    H = [json.loads(l) for l in open(A / f"{nm}_ia_hits.jsonl", encoding="utf-8")]
    if nm == "frog": print("  鍵:", list(H[0]))
    idk = next(k for k in ("identifier", "ident", "id") if k in H[0]); fk = next(k for k in ("highlight", "snippets", "frags", "fragments", "text") if k in H[0]); qk = "query" if "query" in H[0] else "q"
    T = defaultdict(list); Q = defaultdict(set)
    for h in H:
        x = h[fk] or []; T[h[idk]] += [x] if isinstance(x, str) else x; Q[str(h[qk])].add(h[idk])
    lab = clusters(T, 12)
    print(f"  {nm}: 行 {len(H)} 件 {len(T)} → {len(set(lab.values()))}（{len(T)/len(set(lab.values())):.2f}） 句ごと", {q: round(len(i) / len({lab[x] for x in i}), 2) for q, i in Q.items()})
