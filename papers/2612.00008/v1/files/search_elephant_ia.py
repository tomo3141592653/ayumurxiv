"""杭につながれた象の話の版を Internet Archive の全文検索で年代ごとに集める（1900〜2012）。

企画の「検索語の偏り」への対策: 言い回しの違う独立な検索語の組をいくつも使い、どの組で見つけたかを列に残す。
細部（子象・痛み・重さ）を含む句だけで探すと細部のある版だけが見つかるので、細部を含まない句（small stake・tiny stake など）も入れる。
結果は elephant_ia_hits.jsonl（1 行 1 件: 組の名前・資料・年・題・強調の断片）。要素の判定はしない（人が断片か本文を読む）。

  uv run --no-project python ayumu-lab/research/animal-parables/search_elephant_ia.py
"""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "elephant_ia_hits.jsonl"
UA = {"User-Agent": "lit-check"}
QUERIES = {
    # 全文検索で近さが効くのは句だけ（語の AND は本一冊のどこかに散っていても当たる）
    # 細部を含む句（子象の経験・痛み・重さ・場所）
    "when_baby_elephant": '"when the elephant was a baby"',
    "as_a_baby_elephant": '"as a baby, the elephant"',
    "baby_elephant_chained": '"baby elephant is chained"',
    "baby_elephant_tied": '"baby elephant is tied"',
    "train_baby_elephants": '"train baby elephants"',
    "elephant_remembers": '"elephant remembers the"',
    "ton_elephant_stake": '"ton elephant" AND "stake"',
    # 細部を含まない句（杭と象だけ）
    "small_stake": '"elephant" AND "small stake"',
    "tiny_stake": '"elephant" AND "tiny stake"',
    "tied_to_a_stake_elephant": '"elephant tied to a"',
    "chained_to_a_stake_elephant": '"elephant chained to a"',
    "circus_elephant_stake": '"circus elephant" AND "stake"',
}
DECADES = [(1900, 1939), (1940, 1959), (1960, 1969), (1970, 1979), (1980, 1984), (1985, 1989), (1990, 1994), (1995, 1999), (2000, 2005), (2006, 2012)]


def search(q, y0, y1, n=40):
    full = f"({q}) AND year:[{y0} TO {y1}]"
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page="
         + str(n) + "&user_query=" + urllib.parse.quote_plus(full))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
    b = d["response"]["body"]["hits"]
    out = []
    for h in b["hits"]:
        f = h.get("fields", {})
        snips = [re.sub(r"\s+", " ", t).replace("{{{", "[").replace("}}}", "]") for t in h.get("highlight", {}).get("text", [])]
        out.append(dict(identifier=f.get("identifier"), year=f.get("year"), title=f.get("title"), snippets=snips))
    return b.get("total"), out


def main():
    seen = set()
    if OUT.exists():
        for l in OUT.read_text().splitlines():
            r = json.loads(l)
            seen.add((r["query"], r["identifier"]))
    with OUT.open("a") as fo:
        for name, q in QUERIES.items():
            for y0, y1 in DECADES:
                try:
                    total, hits = search(q, y0, y1)
                except Exception as e:  # 一つの検索の失敗で全体を止めない。失敗は記録して次へ
                    print(f"{name} {y0}-{y1}: 検索に失敗 {e}")
                    continue
                new = 0
                for h in hits:
                    if (name, h["identifier"]) in seen:
                        continue
                    seen.add((name, h["identifier"]))
                    fo.write(json.dumps(dict(query=name, decade=f"{y0}-{y1}", **h), ensure_ascii=False) + "\n")
                    new += 1
                print(f"{name:26s} {y0}-{y1}: 全 {total} 件、新しく {new} 件", flush=True)
                time.sleep(1.0)


if __name__ == "__main__":
    main()
