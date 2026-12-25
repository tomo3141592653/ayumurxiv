"""寓話（カエル・サル・ゾウ）: versions.csv は同じ本の別スキャン・重刷を既に1つにまとめてある（＝L1 作品）。
元の論文が付けた surface_match（特徴のある文言の一致）と same_author（同じ著者の再録・改訂）で写しを元の版へ寄せて L2 文にし、
年代ごとの版の数・値の割合・値の初出の年を前後で比べる。"""
import csv, json, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[3])
D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00008/v1/files"
rows = list(csv.DictReader(open(D / "versions.csv", encoding="utf-8")))
ext = list(csv.DictReader(open(D / "versions_monkey_ext.csv", encoding="utf-8")))
for r in ext: r["ext"] = "1"
rows += ext
by = {r["vid"]: r for r in rows}
cl = json.loads((D / "clusters.json").read_text())
# surface_match が版の番号でなく名前で書かれているもの（元の表の注と fragsim.py の PAIRS から）
NAME = {"Scripture1895": "F1895", "Scott": "F1903S", "Scott1903": "F1903S", "Peloubet1897": "F1897P", "RockProducts1912": "F1912R",
        "Hygeia1929": "F1929H", "Kirkpatrick1909": "F1909K", "Cyclopedia1911": "F1911", "SST1934": "F1934", "PetroleumWeek1959": "F1959PW"}
par = {r["vid"]: r["vid"] for r in rows}
def f(x):
    while par[x] != x:
        par[x] = par[par[x]]; x = par[x]
    return x
unmapped = []
for r in rows:
    sm = r["surface_match"].strip()
    if not sm: continue
    for part in sm.split(";"):
        key = re.split(r"[:(（]", part.strip())[0].strip()
        tgt = key if key in by else NAME.get(key)
        if tgt is None: unmapped.append((r["vid"], part)); continue
        a, b = f(r["vid"]), f(tgt)
        if a != b:
            # 年の早い方を根にする
            if int(by[a]["year"]) <= int(by[b]["year"]): par[b] = a
            else: par[a] = b
print("元の版を表の中に見つけられなかった写し:", unmapped)
print("same_author で surface_match の無い版:", [r["vid"] for r in rows if r["attribution"] == "same_author" and not r["surface_match"]])
def codes(r):
    c = cl.get(r["story"], {}); out = {}
    for d in filter(None, r["details"].split(";")):
        k, _, v = d.removesuffix("@own").partition("=")
        out.setdefault(k, set())
        if v: out[k].add(c.get(k, {}).get(v, v))
    return out
groups = defaultdict(list)
for r in rows: groups[f(r["vid"])].append(r)
def dec(y): return f"{int(y)//10*10}s"
print("\n## 1. 版の数（L1 作品 → L2 文）")
for story in ["frog", "monkey", "elephant"]:
    R = [r for r in rows if r["story"] == story]
    G = {k: v for k, v in groups.items() if by[k]["story"] == story}
    sizes = sorted((len(v) for v in G.values()), reverse=True)
    print(f"\n{story}: L1 {len(R)} → L2 {len(G)}（膨らみ {len(R)/len(G):.2f}）。大きいかたまり {sizes[:6]}、写しを持つかたまり {sum(1 for s in sizes if s>1)}")
    c1 = Counter(dec(r["year"]) for r in R); c2 = Counter(dec(by[k]["year"]) for k in G)
    ds = sorted(c1)
    print("| 年代 | " + " | ".join(ds) + " |"); print("|---|" + "---|" * len(ds))
    print("| L1 | " + " | ".join(str(c1[d]) for d in ds) + " |")
    print("| L2 | " + " | ".join(str(c2[d]) for d in ds) + " |")
    print("| L1/L2 | " + " | ".join(f"{c1[d]/c2[d]:.2f}" if c2[d] else "—" for d in ds) + " |")
print("\n## 2. 枠ごとの値の数（L1 → L2。L2 は元の版＝かたまりで年のいちばん早い版の値）と初出の年")
moved = []
for story in ["frog", "monkey", "elephant"]:
    R = [r for r in rows if r["story"] == story]
    roots = [by[k] for k in groups if by[k]["story"] == story]
    slots = sorted({k for r in R for k, v in codes(r).items() if v})
    print(f"\n### {story}")
    for s in slots:
        def tally(rs):
            c = Counter(); first = {}
            for r in rs:
                for v in codes(r).get(s, ()):
                    c[v] += 1; first[v] = min(first.get(v, 9999), int(r["year"]))
            return c, first
        c1, f1 = tally(R); c2, f2 = tally(roots)
        if sum(c1.values()) < 5: continue
        top1 = [v for v, _ in c1.most_common()]; top2 = [v for v, _ in c2.most_common()]
        line = ", ".join(f"{v} {c1[v]}→{c2[v]}" for v in top1[:6])
        flag = ""
        if top1[:1] != top2[:1] or (len(c1) > 1 and (c1.most_common()[0][1] > c1.most_common()[1][1]) != (len(c2) > 1 and c2.most_common()[0][1] > c2.most_common()[1][1])):
            flag = "  ←首位が動く"; moved.append((story, s))
        fy = [v for v in f1 if f2.get(v) != f1[v]]
        fl2 = ("  初出が動く: " + ", ".join(f"{v} {f1[v]}→{f2.get(v,'消える')}" for v in fy)) if fy else ""
        print(f"  {s}: {line}{flag}{fl2}")
print("\n首位が動いた枠:", moved)
print("\n## 3. カエルの熱い側の値（元の論文 表4: 言い直しだけで hot 4→0、boiling 7・32）")
def hotval(r):
    # clusters.json は boiling を hot にまとめるので、ここだけ元の語で見る（"hot pot" は hot）
    for d in r["details"].split(";"):
        if d.startswith("F_boil_jump="):
            v = d.split("=", 1)[1].removesuffix("@own")
            return "boiling" if v.startswith("boil") else "hot"
    return None
for label, rs in [("L1（写しも数える）", [r for r in rows if r["story"] == "frog"]),
                  ("L2（かたまりの元の版）", [by[k] for k in groups if by[k]["story"] == "frog"]),
                  ("元の論文の切り方（surface_match も same_author も無い版）", [r for r in rows if r["story"] == "frog" and not r["surface_match"] and r["attribution"] not in ("same_author", "origin")])]:
    t = Counter()
    for r in rs:
        v = hotval(r)
        if v and not r["caveat"].startswith("年"): t[("〜1966" if int(r["year"]) <= 1966 else "1967〜", v)] += 1
    print(f"  {label}: " + ", ".join(f"{k[0]} {k[1]} {v}" for k, v in sorted(t.items())))
with open(Path(__file__).resolve().parent / "fables_clusters.csv", "w", encoding="utf-8", newline="") as fo:
    w = csv.writer(fo); w.writerow(["vid", "story", "year", "text_root", "cluster_size", "surface_match", "attribution"])
    for r in rows: w.writerow([r["vid"], r["story"], r["year"], f(r["vid"]), len(groups[f(r["vid"])]), r["surface_match"], r["attribution"]])
