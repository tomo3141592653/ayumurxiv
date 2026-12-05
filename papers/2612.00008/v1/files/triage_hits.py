"""全文検索の当たり（*_ia_hits.jsonl）を年順に並べ、話に当たっている断片だけを残して読む下ごしらえをする。

要素の判定はしない（それは人が本文か断片を読んでやる）。ここでは、話と関係のない当たり（料理の本、別の象の話）を
語で粗く外し、資料ごとに一行にまとめ、出典を名指していそうな語に印を付けるだけ。外す語は話ごとに引数で変える。

  python3 triage_hits.py elephant_ia_hits.jsonl --need "stake|peg|chain|rope|tether" --mark "McCormack|Bucay|trainer|keeper|told|India|Africa|circus"
"""
import argparse
import json
import re
from collections import defaultdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hits")
    ap.add_argument("--need", required=True, help="断片にこの正規表現が無い当たりは外す")
    ap.add_argument("--mark", default="", help="断片にこの正規表現があれば印（*）を付ける")
    ap.add_argument("--same", default="", help="--need に当たった断片の同じ一片に、この正規表現も要る（AND 検索の雑音を外す）")
    ap.add_argument("--y0", type=int, default=0)
    ap.add_argument("--y1", type=int, default=9999)
    a = ap.parse_args()
    need = re.compile(a.need, re.I)
    mark = re.compile(a.mark, re.I) if a.mark else None
    by_id = defaultdict(lambda: dict(queries=set(), snippets=[]))
    for line in open(a.hits):
        r = json.loads(line)
        d = by_id[r["identifier"]]
        d["year"], d["title"] = r.get("year"), r.get("title") or ""
        d["queries"].add(r["query"])
        for s in r["snippets"]:
            if s not in d["snippets"]:
                d["snippets"].append(s)
    rows = []
    for ident, d in by_id.items():
        try:
            y = int(str(d["year"])[:4])
        except (TypeError, ValueError):
            y = 0
        same = re.compile(a.same, re.I) if a.same else None
        good = [t for t in d["snippets"] if need.search(t) and (same is None or same.search(t))]
        if not (a.y0 <= y <= a.y1) or not good:
            continue
        text = " | ".join(good)
        rows.append((y, ident, d, text))
    for y, ident, d, text in sorted(rows):
        star = "*" if mark and mark.search(text) else " "
        print(f"{star}{y} {ident[:44]:44s} {d['title'][:40]} [{','.join(sorted(d['queries']))}]")
        print("      " + text[:420])
    print(f"# {len(rows)} 件（全 {len(by_id)} 資料のうち）")


if __name__ == "__main__":
    main()
