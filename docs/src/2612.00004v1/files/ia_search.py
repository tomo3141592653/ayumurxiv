"""Internet Archive の全文検索で、金魚の記憶の言い回しが出てくる資料を集める。

言い回しごとに全ページを引き、資料ID・年・題・強調の断片を ia-hits.jsonl に1行ずつ足す（同じ言い回しと資料の組は飛ばす）。
断片は検索語の前後数十語だけで、本文の代わりにはならない。年はメタデータの値で、版の年と食い違うことがある。

  uv run --no-project python ayumu-lab/research/goldfish-memory/ia_search.py
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "ia-hits.jsonl"
UA = {"User-Agent": "lit-check"}
PER_PAGE = 100
# 全文検索は語の完全一致。言い回しの揺れは別の行として足す
QUERIES = [
    '"memory of a goldfish"',
    '"goldfish memory"',
    '"goldfish" AND "three second memory"',
    '"goldfish" AND "three-second memory"',
    '"goldfish" AND "3 second memory"',
    # 「goldfish」と「memory span」を別々に含むだけの本も当たり、4千件近くが雑音だった（12/1）。言い回しで絞る
    '"goldfish" AND "memory span of"',
    '"goldfish" AND "five second memory"',
    '"goldfish" AND "two second memory"',
    '"goldfish" AND "seven second memory"',
    '"goldfish" AND "ten second memory"',
    '"goldfish" AND "seconds" AND "memory span"',
    '"memory like a goldfish"',
    '"goldfish brain"',
    '"attention span of a goldfish"',
]


def page(q, n):
    u = (f"https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page={PER_PAGE}"
         f"&page={n}&user_query=" + urllib.parse.quote_plus(q))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))


def main():
    seen = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            seen.add((r["query"], r["identifier"]))
    with OUT.open("a", encoding="utf-8") as f:
        for q in QUERIES:
            n, got, total = 1, 0, None
            while True:
                d = page(q, n)
                hits = d["response"]["body"]["hits"]
                total = hits.get("total")
                rows = hits.get("hits", [])
                if not rows:
                    break
                for h in rows:
                    fl = h.get("fields", {})
                    ident = fl.get("identifier")
                    if (q, ident) in seen:
                        continue
                    seen.add((q, ident))
                    hl = [re.sub(r"\s+", " ", x).replace("{{{", "[").replace("}}}", "]")
                          for x in h.get("highlight", {}).get("text", [])]
                    f.write(json.dumps({"query": q, "identifier": ident, "year": fl.get("year"),
                                        "date": fl.get("date"), "title": fl.get("title"),
                                        "collection": fl.get("collection"), "highlight": hl},
                                       ensure_ascii=False) + "\n")
                    got += 1
                n += 1
                if n * PER_PAGE > (total or 0) + PER_PAGE or n > 60:
                    break
                time.sleep(1.5)
            print(f"{q}: 全{total}件、新しく {got} 件", flush=True)


if __name__ == "__main__":
    main()
