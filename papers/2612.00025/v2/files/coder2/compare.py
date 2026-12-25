"""一人目（goldfish_clusters.csv、fables_clusters.csv）と二人目（coder2/*_labels.csv）のまとめを比べる。
件の組ごとの一致（両方が同じかたまりとした組・片方だけ）、偶然を引いた一致（調整ランド指数 ARI ＝ 組のカッパに当たる）、数、食い違った組。"""
import csv, sys
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parent
def load(p, **k): return list(csv.DictReader(open(p, encoding="utf-8-sig"), **k))
def agree(a, b):
    ks = sorted(a); assert set(a) == set(b), set(a) ^ set(b)
    A = {p for p in combinations(ks, 2) if a[p[0]] == a[p[1]]}; B = {p for p in combinations(ks, 2) if b[p[0]] == b[p[1]]}
    N = comb(len(ks), 2); both = len(A & B); ex = len(A) * len(B) / N; mx = (len(A) + len(B)) / 2
    return dict(n=len(ks), c1=len(set(a.values())), c2=len(set(b.values())), pairs1=len(A), pairs2=len(B), both=both, only1=len(A - B), only2=len(B - A),
                raw=1 - len(A ^ B) / N, jaccard=both / len(A | B) if A | B else 1, ari=(both - ex) / (mx - ex) if mx != ex else 1), sorted(A - B), sorted(B - A)
def show(name, a, b):
    r, o1, o2 = agree(a, b)
    print(f"{name}: 件 {r['n']} | かたまり 一人目 {r['c1']} 二人目 {r['c2']} | 同じとした組 {r['pairs1']} / {r['pairs2']}、両方 {r['both']}、一人目だけ {r['only1']}、二人目だけ {r['only2']} | 全部の組の一致 {r['raw']:.4f}、Jaccard {r['jaccard']:.3f}、ARI {r['ari']:.3f}")
    return o1, o2
def goldfish():
    key = {r["id"]: int(r["n"]) for r in load(H / "goldfish_key.csv")}
    one = {int(r["n"]): r for r in load(R / "goldfish_clusters.csv")}
    two = {key[r["id"]]: r for r in load(H / "goldfish_labels.csv")}
    return one, two
if __name__ == "__main__":
    one, two = goldfish()
    frag = {int(r["n"]): r for r in one.values()}
    for lv in ["work", "text", "formula"]:
        a = {n: r[lv] for n, r in one.items()}; b = {n: r[lv] for n, r in two.items()}
        o1, o2 = show("金魚 " + lv, a, b)
        big = {n for n in a if a[n] == "openstax_urban_legend"} if lv == "text" else set()
        if lv == "text":
            k = [n for n in a if n not in big]; show("  OpenStax の18件を除く", {n: a[n] for n in k}, {n: b[n] for n in k})
        print("   一人目だけ:", o1[:60]); print("   二人目だけ:", o2[:60])
    for s in ["frog", "monkey", "elephant"]:
        p = H / f"{s}_labels.csv"
        if not p.exists(): continue
        key = {r["id"]: r["vid"] for r in load(H / f"{s}_key.csv")}
        c1 = {r["vid"]: r["text_root"] for r in load(R / "fables_clusters.csv")}
        b = {key[r["id"]]: r["text"] for r in load(p)}
        o1, o2 = show(s, {v: c1[v] for v in b}, b); print("   一人目だけ:", o1); print("   二人目だけ:", o2)
