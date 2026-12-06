"""年の訂正・除外（date_corrections.json）を入れた後の、断片単位の数をまとめて出す（作品単位は tally_works.py）。
  python3 tally_all.py → results_all.md
出すもの: 1800–1839 と 1840–1899 の砂の割合（断片単位）、比喩だけ・記述だけの年代別、ジャンル・地域の層別、立場が assert のものだけの比。"""
import collections, json, re
CORR = json.load(open("date_corrections.json"))
FIX = {k: v["year"] for k, v in CORR.items() if "year" in v}
EXCL = {k for k, v in CORR.items() if v.get("exclude")}
G = json.load(open("genre_out.json")); ST = json.load(open("stance_out.json"))
SETS = [("A", "coderA_items.json", ["coderA_agy2_out.json"]), ("B", "coderB_items.json", ["coderB_agy_out.json"]),
        ("C", "coderC_items.json", ["coderC1_agy_out.json", "coderC2_agy_out.json"])]
seen = {}; excluded = 0; dup = 0
for s, items, outs in SETS:
    it = {x["id"]: x for x in json.load(open(items))}
    for o in outs:
        for r in json.load(open(o)):
            x = it[r["id"]]
            if x["_ident"] in EXCL: excluded += 1; continue
            k = re.sub(r"[^a-z]", "", re.sub(r"\[|\]", "", x["snippet"]).lower())[20:70]
            if k in seen: dup += 1; continue
            seen[k] = dict(y=FIX.get(x["_ident"], int(x["_year"])), place=r["place"], kind=r["kind"],
                           g=G.get(x["_title"], {"genre": "?", "region": "?"}), stance=ST.get(s + r["id"], "?"))
P = [v for v in seen.values() if v["place"] in ("sand", "bush", "mixed")]
L = [f"# 断片単位（訂正後）", f"除外 {excluded}、重複 {dup}、残り {len(seen)}（場所あり {len(P)}）", ""]
def split(rows, label):
    a = [v for v in rows if 1800 <= v["y"] < 1840]; b = [v for v in rows if v["y"] >= 1840]; pre = [v for v in rows if v["y"] < 1800]
    sa = sum(v["place"] == "sand" for v in a); sb = sum(v["place"] == "sand" for v in b)
    L.append(f"- {label}: 〜1799 {sum(v['place']=='sand' for v in pre)}/{len(pre)}、1800–1839 {sa}/{len(a)}、1840–1899 {sb}/{len(b)}")
split(P, "全体")
split([v for v in P if v["stance"] == "assert"], "assert のみ")
split([v for v in P if v["kind"] == "metaphor"], "比喩のみ")
split([v for v in P if v["kind"] == "description"], "記述のみ")
L += ["", "## 年代別（比喩 / 記述）", "| 年代 | 比喩 砂/n | 記述 砂/n | 全体 茂み |", "|---|---|---|---|"]
for d in range(1760, 1900, 10):
    m = [v for v in P if d <= v["y"] < d + 10 and v["kind"] == "metaphor"]; e = [v for v in P if d <= v["y"] < d + 10 and v["kind"] == "description"]
    allb = sum(1 for v in P if d <= v["y"] < d + 10 and v["place"] == "bush")
    if m or e: L.append(f"| {d}s | {sum(v['place']=='sand' for v in m)}/{len(m)} | {sum(v['place']=='sand' for v in e)}/{len(e)} | {allb} |")
for key in ("genre", "region"):
    L += ["", f"## {key}（砂/n、〜1839 と 1840〜）"]
    c = collections.defaultdict(lambda: [0, 0, 0, 0])
    for v in P:
        e = 0 if v["y"] < 1840 else 1; c[v["g"][key]][2*e] += v["place"] == "sand"; c[v["g"][key]][2*e+1] += 1
    for k, x in sorted(c.items()): L.append(f"- {k}: 〜1839 {x[0]}/{x[1]}、1840〜 {x[2]}/{x[3]}")
open("results_all.md", "w").write("\n".join(L)); print("\n".join(L))
