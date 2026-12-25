"""カマス: features.csv（語り直し1行）と edges.csv（子→親、mode: translation/quote/copy/summary）。
quote と copy の辺で子を親へ寄せて L2 文にする（translation を入れる版も出す）。"""
import csv, os, re
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[3])
D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00003/v1/files"
F = list(csv.DictReader(open(D / "features.csv", encoding="utf-8")))
E = list(csv.DictReader(open(D / "edges.csv", encoding="utf-8")))
by = {f["id"]: f for f in F}
def year(f):
    m = re.match(r"\d{4}", f["year"]); return int(m.group()) if m else None
def cluster(modes):
    par = {f["id"]: f["id"] for f in F}
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for e in E:
        if e["mode"] in modes and e["child"] in par and e["parent"] in par:
            a, b = find(e["child"]), find(e["parent"])
            if a != b:
                ya, yb = year(by[a]) or 9999, year(by[b]) or 9999
                if ya <= yb: par[b] = a
                else: par[a] = b
    g = defaultdict(list)
    for f in F: g[find(f["id"])].append(f["id"])
    return g
def yn(v): return "yes" if v.startswith("yes") else "no" if v.startswith("no") else "?"
def per(y): return "年なし" if y is None else "〜1899" if y < 1900 else "1900–49" if y < 1950 else "1950〜"
print("辺の mode:", Counter(e["mode"] for e in E), " 辺で親が表に無い:", [e["parent"] for e in E if e["parent"] not in by])
for label, modes in [("L1 作品（1行1件）", set()), ("L2 文（quote・copy を寄せる）", {"quote", "copy"}), ("L2+訳（translation も寄せる）", {"quote", "copy", "translation"})]:
    g = cluster(modes); roots = [by[k] for k in g]
    print(f"\n## {label}: {len(roots)}（膨らみ {len(F)/len(roots):.2f}）、2件以上のかたまり {[v for v in g.values() if len(v)>1]}")
    P = ["〜1899", "1900–49", "1950〜", "年なし"]
    c = Counter(per(year(r)) for r in roots)
    print("  時期ごと: " + ", ".join(f"{p} {c[p]}" for p in P))
    for col in ["starvation", "human_lesson"]:
        t = Counter((per(year(r)), yn(r[col])) for r in roots)
        first = min((year(r) for r in roots if yn(r[col]) == "yes" and year(r)), default=None)
        print(f"  {col}: " + ", ".join(f"{p} yes {t[(p,'yes')]}/no {t[(p,'no')]}/? {t[(p,'?')]}" for p in P[:3]) + f"  初出 {first}")
