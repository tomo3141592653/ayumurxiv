"""要素は引用の系統に沿って受け継がれるか、を数える。

features.csv（本文を読んで付けた要素）と edges.csv（引用・文言の写しの辺）を読み、
辺の両端で要素が一致する割合を、同じ時代の資料を無作為に親に置き換えた場合と比べる。

要素の値は人が本文を読んで付けたもので、ここでは「yes で始まるか」を 1/0 に直すだけ。
断片だけの資料（read=S）は既定で外す（--include-fragments で入れる）。

  uv run --no-project python ayumu-lab/research/pike-glass/analyze.py [--window 15] [--n 20000]
"""
import argparse, csv, random, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 感度分析で別の判定を使うときは、環境変数 PIKE_FEATURES に CSV の場所を渡す
import os as _os
FEATURES_CSV = Path(_os.environ.get("PIKE_FEATURES") or HERE / "features.csv")
FEATURES = ["newcomers_eaten", "starvation", "human_lesson", "stunned", "pike"]


def load(include_fragments):
    rows = {}
    for r in csv.DictReader(open(FEATURES_CSV, encoding="utf-8")):
        if r["read"] != "R" and not include_fragments:
            continue
        try:
            r["y"] = int(str(r["year"]).rstrip("?"))
        except ValueError:
            continue  # 年の分からない資料は時代の比較に使えない
        v = {}
        for f in FEATURES[:-1]:
            v[f] = 1 if r[f].strip().lower().startswith("yes") else 0
        pred = r["predator"].lower()
        v["pike"] = 1 if any(k in pred for k in ("pike", "hecht", "brochet")) else 0
        r["v"] = v
        rows[r["id"]] = r
    return rows


def agree(a, b, feats):
    return sum(a["v"][f] == b["v"][f] for f in feats) / len(feats)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--window", type=int, default=15, help="無作為の親を選ぶ年の幅（元の親の年 ± window）")
    ap.add_argument("--n", type=int, default=20000)
    ap.add_argument("--type", choices=["all", "cite", "wording"], default="all")
    ap.add_argument("--include-fragments", action="store_true")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--min-child-year", type=int, default=0, help="子がこの年以降の辺だけ使う")
    ap.add_argument("--drop-parent", nargs="*", default=[], help="この資料を親とする辺を外す（親が偏っている影響を見る）")
    ap.add_argument("--genre-matched", action="store_true", help="無作為の親を、元の親と同じジャンル（A/P/M）から選ぶ")
    a = ap.parse_args()
    rows = load(a.include_fragments)
    edges = []
    for e in csv.DictReader(open(HERE / "edges.csv", encoding="utf-8")):
        if a.type != "all" and e["type"] != a.type:
            continue
        c, p = rows.get(e["child"]), rows.get(e["parent"])
        if not c or not p or c["y"] < a.min_child_year or p["id"] in a.drop_parent:
            continue
        pool = [r for r in rows.values()
                if r["id"] not in (c["id"],) and abs(r["y"] - p["y"]) <= a.window and r["y"] <= c["y"]
                and (not a.genre_matched or r["genre"] == p["genre"])]
        if len(pool) < 2:
            continue
        edges.append((c, p, pool))
    print(f"資料 {len(rows)} 件、使える辺 {len(edges)} 本（type={a.type}, 年の幅 ±{a.window}, ジャンルをそろえる={a.genre_matched}, 外した親={a.drop_parent}）")
    for feats, name in [(FEATURES, "5要素の平均")] + [([f], f) for f in FEATURES]:
        obs = statistics.mean(agree(c, p, feats) for c, p, _ in edges)
        rng = random.Random(a.seed)
        null = []
        for _ in range(a.n):
            null.append(statistics.mean(agree(c, rng.choice(pool), feats) for c, _, pool in edges))
        pval = (1 + sum(x >= obs for x in null)) / (1 + a.n)
        print(f"  {name:20s} 辺の一致 {obs:.3f}  無作為の親 {statistics.mean(null):.3f}（95%: {sorted(null)[int(0.025*a.n)]:.3f}–{sorted(null)[int(0.975*a.n)]:.3f}）  片側 p = {pval:.4f}")

    print("\n  親→子の移り方（1=ある, 0=ない）: 保持 1→1 / 喪失 1→0 / 獲得 0→1 / 0→0")
    for f in FEATURES:
        cnt = {"11": [], "10": [], "01": [], "00": []}
        for c, p, _ in edges:
            cnt[f"{p['v'][f]}{c['v'][f]}"].append(f"{p['id']}→{c['id']}")
        kept = len(cnt["11"]) / max(1, len(cnt["11"]) + len(cnt["10"]))
        gained = len(cnt["01"]) / max(1, len(cnt["01"]) + len(cnt["00"]))
        print(f"  {f:20s} 保持 {len(cnt['11'])} 喪失 {len(cnt['10'])} 獲得 {len(cnt['01'])} なし {len(cnt['00'])}  保持率 {kept:.2f} 獲得率 {gained:.2f}")
        for k, name in (("10", "喪失"), ("01", "獲得")):
            if cnt[k]:
                print(f"      {name}: " + ", ".join(cnt[k]))


if __name__ == "__main__":
    main()
