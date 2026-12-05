"""査読(12/5 夜)への対応: 象の主検定の 29 版を、agy が元の判定を伏せて付けた出典の書き方で、もう一度検定する。
  python3 coder3_elephant_score.py coder3_elephant_agy_1205.md > coder3_elephant_score_1205.txt
版単位の置換検定（1 万回、novelty.py と同じ）と、同じ親を写した named の版を一つにまとめた厳密な置換の両方を、僕の判定と agy の判定で出す。
"""
import csv, itertools, json, random, sys
from collections import Counter
from novelty import per_version
t = open(sys.argv[1]).read(); t = t[t.index("の答え"):]
ans = {a["item"]: a for a in json.loads(t[t.index("["):t.rindex("]")+1])}
key = json.load(open("coder3_elephant_key.json"))
rows = [r for r in csv.DictReader(open("versions.csv")) if r["story"] == "elephant" and r["text"] in ("full", "probed")]
rows.sort(key=lambda r: int(r["year"][:4]))
vids = [r["vid"] for r in rows][2:]
pv = per_version(rows, 2, True)
ns = {v: p[1] for v, p in zip(vids, pv)}
BY = {r["vid"]: r for r in rows}
mine = {v: BY[v]["attribution"] for v in key["pick"]}
his = {v: ans[i]["attribution"] for i, v in enumerate(key["pick"])}
copy_mine = {v: bool(BY[v]["surface_match"]) for v in key["pick"]}
cands = key["cands"]
copy_his = {v: bool(ans[i].get("copy_of")) for i, v in enumerate(key["pick"])}
def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b); pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return po, (po - pe) / (1 - pe)
print("一致（出典の書き方）: %.2f、κ=%.2f" % kappa([mine[v] for v in key["pick"]], [his[v] for v in key["pick"]]))
print("一致（写しか）: %.2f、κ=%.2f" % kappa([copy_mine[v] for v in key["pick"]], [copy_his[v] for v in key["pick"]]))
print("僕の判定の群:", dict(Counter(mine.values())), "\nagy の群:", dict(Counter(his.values())))
POOL = ("generic", "none", "first_person")
def test(lab, label):
    d = lambda L, grp: [ns[v] for v in key["pick"] if lab[v] in grp]
    a, b = d(lab, ("named",)), d(lab, POOL)
    if not a or not b:
        print(label, ": named または比較群が空で推定不能"); return
    obs = sum(a)/len(a) - sum(b)/len(b)
    items = [(lab[v] in ("named",) or lab[v] in POOL, ns[v], v) for v in key["pick"]]
    items = [(lab[v], ns[v]) for v in key["pick"] if lab[v] in ("named",) + POOL]
    labs = [x[0] for x in items]; vals = [x[1] for x in items]
    rng = random.Random(1204); hits = 0
    for _ in range(10000):
        s = labs[:]; rng.shuffle(s)
        A = [n for l, n in zip(s, vals) if l == "named"]; B = [n for l, n in zip(s, vals) if l in POOL]
        hits += (sum(A)/len(A) - sum(B)/len(B)) <= obs + 1e-12
    print(f"{label}: named {len(a)} 版 {sum(a)/len(a):.2f}、比較群 {len(b)} 版 {sum(b)/len(b):.2f}、差 {obs:+.3f}、版単位の置換 p={hits/10000:.4f}")
    named_v = [v for v in key["pick"] if lab[v] == "named"]
    # 同じ親を写した named の版を一つにまとめる（親は僕の surface_match で）
    grp = {}
    for v in named_v:
        par = BY[v]["surface_match"].split(":")[0] or v
        grp.setdefault(par, []).append(ns[v])
    units = [sum(x)/len(x) for x in grp.values()]
    others = vals_o = [ns[v] for v in key["pick"] if lab[v] in POOL]
    U = units + others; k = len(units)
    if k < 1 or k >= len(U): print("   まとめ: 推定不能"); return
    obs2 = sum(units)/k - sum(others)/len(others)
    n = h = 0
    for idx in itertools.combinations(range(len(U)), k):
        A = [U[i] for i in idx]; B = [U[i] for i in range(len(U)) if i not in idx]
        n += 1; h += (sum(A)/k - sum(B)/len(B)) <= obs2 + 1e-12
    print(f"   親ごとにまとめた named {k} 単位、差 {obs2:+.3f}、厳密な置換（{n} 通り）p={h/n:.4f}")
test(mine, "僕の判定")
test(his, "agy の判定")
print("\n版ごとの食い違い（僕 → agy）")
for v in key["pick"]:
    if mine[v] != his[v]:
        print(f"  {v} {BY[v]['year']}  {mine[v]} → {his[v]}  新しい枠 {ns[v]}")
