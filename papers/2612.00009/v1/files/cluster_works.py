"""断片を「同じ文の写し・同じ本の別スキャン」でまとめる（OCR の揺れで完全一致の重複除去をすり抜けたもの）。
断片の本文（角括弧を除き英字だけにしたもの）の類似度（difflib の ratio）が 0.75 以上の組を同じ群にし、群ごとに 1 件と数える。
年の訂正・除外（date_corrections.json）を先に入れる。結果は clusters.json（群の一覧）と results_clusters.md（年代別の群単位の数）。
  python3 cluster_works.py"""
import collections, difflib, json, math, re
CORR = json.load(open("date_corrections.json"))
FIX = {k: v["year"] for k, v in CORR.items() if "year" in v}; EXCL = {k for k, v in CORR.items() if v.get("exclude")}
WORK = {k: v["work"] for k, v in CORR.items() if "work" in v}
import os
SETS = [("coderA_items.json", ["coderA_agy2_out.json"]), ("coderB_items.json", ["coderB_agy_out.json"]),
        ("coderC_items.json", ["coderC1_agy_out.json", "coderC2_agy_out.json"])]
if os.environ.get("NO_B"): SETS = [s for s in SETS if "coderB" not in s[0]]  # 砂寄りの句の集合 B を抜いた確かめ
P = []
for items, outs in SETS:
    it = {x["id"]: x for x in json.load(open(items))}
    for o in outs:
        for r in json.load(open(o)):
            x = it[r["id"]]
            if x["_ident"] in EXCL: continue
            if os.environ.get("NO_NEWS") and x["_ident"].startswith("per_"): continue  # 号ごとの新聞（16 件）を抜いた確かめ
            t = re.sub(r"[^a-z ]", "", re.sub(r"\[|\]", "", x["snippet"]).lower()); t = re.sub(r"\s+", " ", t).strip()
            P.append(dict(id=r["id"], ident=x["_ident"], title=x["_title"], y=FIX.get(x["_ident"], int(x["_year"])), place=r["place"], kind=r["kind"], t=t))
# 完全連結（群の中のどの 2 件も類似度 0.75 以上）でまとめる。最初は単連結（union-find）にしていたが、
# 「追われると頭を〜に」という同じ枠の文が連鎖して、砂のスパージョンと茂みのガスリーが 28 件の一つの群になった（agy 査読5の後に発見）。
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
n = len(P); D = np.zeros((n, n))
for i in range(n):
    for j in range(i + 1, n):
        same = (WORK.get(P[i]["ident"]) and WORK.get(P[i]["ident"]) == WORK.get(P[j]["ident"])) or P[i]["ident"] == P[j]["ident"]
        D[i, j] = D[j, i] = 0.0 if same else 1 - difflib.SequenceMatcher(None, P[i]["t"], P[j]["t"]).ratio()
lab = fcluster(linkage(squareform(D, checks=False), "complete"), t=0.25, criterion="distance")
parent = list(range(n))
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
first = {}
for i, l in enumerate(lab):
    if l in first: parent[find(i)] = find(first[l])
    else: first[l] = i
for i in range(n):  # 同じ本・同じ作品は必ず一つに（完全連結で分かれた場合の保険）
    for j in range(i + 1, n):
        if D[i, j] == 0.0 and (P[i]["ident"] == P[j]["ident"] or WORK.get(P[i]["ident"])): parent[find(i)] = find(j)
groups = collections.defaultdict(list)
for i, p in enumerate(P): groups[find(i)].append(p)
def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z*z/n; c = (p + z*z/(2*n)) / d; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (max(0, c-h), min(1, c+h))
G = []
for g in groups.values():
    y = min(p["y"] for p in g); c = collections.Counter(p["place"] for p in g)
    top = c.most_common(); place = top[0][0] if len(top) == 1 or top[0][1] > top[1][1] else "mixed"
    kinds = collections.Counter(p["kind"] for p in g).most_common(1)[0][0]
    G.append(dict(y=y, place=place, places=dict(c), kind=kinds, n=len(g), members=[(p["y"], p["ident"], p["title"][:60]) for p in sorted(g, key=lambda p: p["y"])]))
if not (os.environ.get("NO_B") or os.environ.get("NO_NEWS")): json.dump(sorted(G, key=lambda g: g["y"]), open("clusters.json", "w"), indent=1, ensure_ascii=False)
by = collections.defaultdict(collections.Counter)
for g in G: by[g["y"] // 10 * 10][g["place"]] += 1
L = [f"# 群単位（同じ文の写し・別スキャンを 1 つに。完全連結で類似度 0.75 以上）", f"断片 {len(P)} → 群 {len(G)}（2 件以上の群 {sum(1 for g in G if g['n'] > 1)}）", "",
     "| 年代 | 砂 | 茂み | 併記 | n | 砂の割合 | Wilson 95% |", "|---|---|---|---|---|---|---|"]
for d in sorted(by):
    c = by[d]; n = sum(c.values()); lo, hi = wilson(c["sand"], n)
    L.append(f"| {d}s | {c['sand']} | {c['bush']} | {c['mixed']} | {n} | {c['sand']/n:.2f} | {lo:.2f}–{hi:.2f} |")
for a, b in ((1800, 1840), (1840, 1900)):
    s = sum(by[d]["sand"] for d in by if a <= d < b); n = sum(sum(by[d].values()) for d in by if a <= d < b)
    lo, hi = wilson(s, n); L.append(f"\n{a}–{b-1}: 砂 {s}/{n}（{s/n:.2f}、Wilson {lo:.2f}–{hi:.2f}）")
try:
    from scipy.stats import fisher_exact
    s1 = sum(by[d]["sand"] for d in by if 1800 <= d < 1840); n1 = sum(sum(by[d].values()) for d in by if 1800 <= d < 1840)
    s2 = sum(by[d]["sand"] for d in by if d >= 1840); n2 = sum(sum(by[d].values()) for d in by if d >= 1840)
    L.append(f"\nFisher p = {fisher_exact([[s1, n1-s1], [s2, n2-s2]])[1]:.1e}")
except ImportError: pass
open("results_clusters_noB.md" if os.environ.get("NO_B") else "results_clusters_noNews.md" if os.environ.get("NO_NEWS") else "results_clusters.md", "w").write("\n".join(L)); print("\n".join(L))
conf = [g for g in G if len({p for p in g.get("places", [])}) > 1]
for g in sorted(G, key=lambda g: -g["n"])[:8]: print(g["n"], g["place"], g["places"], [m[2][:30] for m in g["members"]][:6])
print("砂と茂みが同じ群に入った群:", sum(1 for g in G if "sand" in g["places"] and "bush" in g["places"]))
