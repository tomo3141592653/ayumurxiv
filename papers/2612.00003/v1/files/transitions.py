"""親→子の移り方（保持・喪失・獲得）と、伝え方ごとの細部の保持を数える。

要素の値は features.csv に人が本文を読んで付けたもの。ここでは3つに分けるだけ:
  あり（yes で始まる）／なし／確かめられない（「—」「不明」「?」や空欄、または断片しか読めていない資料
  〔read=S〕で「あり」でないもの。断片に出てこないことは、本文に無いことの証拠にならない）。
確かめられない値を含む組は数えない。

子が複数の親を持つときは、確かめられる親のうち、どれかにその要素があれば「親にあった」とする。

伝え方ごと（by_mode）では、辺ごとに数える。親を、測っている細部そのものの文言で決めた辺は、
その細部の集計から外す（CIRCULAR）。

  uv run --no-project python ayumu-lab/research/pike-glass/transitions.py [--child-genre P M] [--include-fragments]
"""
import argparse, csv
from collections import defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 感度分析で別の判定を使うときは、環境変数 PIKE_FEATURES に CSV の場所を渡す
import os as _os
FEATURES_CSV = Path(_os.environ.get("PIKE_FEATURES") or HERE / "features.csv")
FEATURES = ["newcomers_eaten", "stunned", "one_inch_stop", "shares_meat", "starvation", "human_lesson"]
DETAILS = ["newcomers_eaten", "stunned", "one_inch_stop", "shares_meat"]
# 子→親の辺を、その細部の文言（「a respectful distance of about an inch」）で決めたもの
CIRCULAR = {("hoover1904", "muller1873"): {"one_inch_stop"}}


def value(r, f):
    """1＝あり、0＝なし、None＝確かめられない。"""
    v = r[f].strip().lower()
    if v.startswith("yes"):
        return 1
    if not v or v.startswith(("—", "-", "不明", "?", "unknown")) or r["read"] == "S":
        return None
    return 0


def load(include_fragments):
    rows = {r["id"]: r for r in csv.DictReader(open(FEATURES_CSV, encoding="utf-8"))
            if r["read"] == "R" or include_fragments}
    edges = [e for e in csv.DictReader(open(HERE / "edges.csv", encoding="utf-8"))
             if e["child"] in rows and e["parent"] in rows]
    return rows, edges


def transitions(rows, edges, genres):
    parents = defaultdict(list)
    for e in edges:
        parents[e["child"]].append(rows[e["parent"]])
    kids = [c for c in parents if rows[c]["genre"] in genres]
    print(f"子 {len(kids)} 件（ジャンル {genres}）。確かめられない値の組は数えない")
    for f in FEATURES:
        n = defaultdict(list)
        skipped = 0
        for c in kids:
            pv = [value(x, f) for x in parents[c]]
            pv = [v for v in pv if v is not None]
            cv = value(rows[c], f)
            if not pv or cv is None:
                skipped += 1
                continue
            n[f"{max(pv)}{cv}"].append(c)
        k, l, g, z = (len(n[x]) for x in ("11", "10", "01", "00"))
        kept = k / (k + l) if k + l else float("nan")
        gain = g / (g + z) if g + z else float("nan")
        print(f"  {f:16s} 保持 {k:2d} 喪失 {l:2d} 獲得 {g:2d} なし {z:2d} 不明 {skipped:2d}  保持率 {kept:.2f}  獲得率 {gain:.2f}"
              + (f"   喪失: {', '.join(n['10'])}" if n["10"] else "") + (f"   獲得: {', '.join(n['01'])}" if n["01"] else ""))


def fisher_greater(a, b, c, d):
    """2×2 表 [[a, b], [c, d]]（逐語の保持 a・喪失 b、要約の保持 c・喪失 d）で、逐語の保持が多い側の片側 p。"""
    r1, r2, c1 = a + b, c + d, a + c
    tot = comb(r1 + r2, c1)
    return sum(comb(r1, x) * comb(r2, c1 - x) for x in range(a, min(r1, c1) + 1)) / tot


def by_mode(rows, edges):
    print("\n伝え方ごとの細部の保持（親にあり、子の値が確かめられる辺だけ。辺ごとに数える）")
    for f in DETAILS:
        res = {"verbatim": [], "summary": []}
        for e in edges:
            if f in CIRCULAR.get((e["child"], e["parent"]), ()):
                continue
            p, c = value(rows[e["parent"]], f), value(rows[e["child"]], f)
            if p != 1 or c is None:
                continue
            m = "summary" if e["mode"] == "summary" else "verbatim"
            res[m].append((e["parent"], e["child"], c))
        v, s = res["verbatim"], res["summary"]
        a, b = sum(x[2] for x in v), len(v) - sum(x[2] for x in v)
        cc, d = sum(x[2] for x in s), len(s) - sum(x[2] for x in s)
        pval = fisher_greater(a, b, cc, d) if v and s else float("nan")
        print(f"  {f:16s} 逐語 {a}/{len(v)}  要約 {cc}/{len(s)}  片側 Fisher p = {pval:.4f}")
        for m, lst in (("逐語", v), ("要約", s)):
            per = defaultdict(lambda: [0, 0])
            for p_, c_, k in lst:
                per[p_][0] += k; per[p_][1] += 1
            print(f"      {m} 親ごと: " + ", ".join(f"{p_} {k}/{n}" for p_, (k, n) in sorted(per.items())))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--child-genre", nargs="*", default=["A", "P", "M"])
    ap.add_argument("--include-fragments", action="store_true")
    a = ap.parse_args()
    rows, edges = load(a.include_fragments)
    print(f"資料 {len(rows)} 件、辺 {len(edges)} 本（断片を含む={a.include_fragments}）")
    transitions(rows, edges, a.child_genre)
    by_mode(rows, edges)


if __name__ == "__main__":
    main()
